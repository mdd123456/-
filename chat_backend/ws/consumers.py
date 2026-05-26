import json
import uuid
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from django.db import models
from django.contrib.auth import get_user_model
from friends.models import Friendship
from groups.models import GroupMember
from chat_messages.models import ChatMessage  # 注意：你的消息应用名
from django.core.cache import cache
import logging
from django.utils import timezone
from ai.models import AISession, AIMessage
from ai.utils import call_deepseek_stream

logger = logging.getLogger(__name__)
User = get_user_model()

class AIConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.user = self.scope['user']
        if self.user.is_anonymous:
            await self.close()
            return

        # 可以创建一个默认会话，或让客户端指定
        self.session_id = None
        await self.accept()

    async def disconnect(self, close_code):
        pass

    async def receive(self, text_data):
        try:
            data = json.loads(text_data)
        except json.JSONDecodeError:
            await self.send_error('消息必须是有效的 JSON')
            return

        msg_type = data.get('type')
        if msg_type == 'ai_message':
            await self.handle_ai_message(data)
        elif msg_type == 'create_session':
            await self.handle_create_session(data)
        elif msg_type == 'list_sessions':
            await self.handle_list_sessions()
        else:
            await self.send_error(f'未知类型: {msg_type}')

    async def handle_ai_message(self, data):
        content = data.get('content')
        session_id = data.get('session_id')

        if not content:
            await self.send_error('消息内容不能为空')
            return

        # 如果没有 session_id，自动创建一个新会话（或使用默认会话）
        if not session_id:
            session = await self.create_session()
            session_id = str(session.id)
        else:
            # 验证 session 是否属于该用户
            session = await self.get_session(session_id)
            if not session:
                await self.send_error('会话不存在或无权限')
                return

        # 保存用户消息
        await self.save_message(session_id, 'user', content)

        # 构建消息历史（最近 N 条）
        history = await self.get_recent_messages(session_id, limit=10)
        messages_for_api = [{"role": msg.role, "content": msg.content} for msg in history]

        # 流式调用 DeepSeek
        full_response = []

        async def on_chunk(chunk):
            full_response.append(chunk)
            # 发送块到客户端
            await self.send(text_data=json.dumps({
                'type': 'ai_chunk',
                'content': chunk,
                'session_id': session_id,
            }))

        await call_deepseek_stream(messages_for_api, on_chunk)

        # 完整响应保存
        full_text = ''.join(full_response)
        await self.save_message(session_id, 'assistant', full_text)

        # 发送完成信号
        await self.send(text_data=json.dumps({
            'type': 'ai_complete',
            'session_id': session_id,
        }))

    async def handle_create_session(self, data):
        title = data.get('title', '新对话')
        session = await self.create_session(title)
        await self.send(text_data=json.dumps({
            'type': 'session_created',
            'session': {
                'id': str(session.id),
                'title': session.title,
                'created_at': session.created_at.isoformat(),
            }
        }))

    async def handle_list_sessions(self):
        sessions = await self.get_sessions()
        await self.send(text_data=json.dumps({
            'type': 'session_list',
            'sessions': [
                {
                    'id': str(s.id),
                    'title': s.title,
                    'created_at': s.created_at.isoformat(),
                    'updated_at': s.updated_at.isoformat(),
                }
                for s in sessions
            ]
        }))

    # ---------- 数据库操作 ----------
    @database_sync_to_async
    def create_session(self, title='新对话'):
        return AISession.objects.create(user=self.user, title=title)

    @database_sync_to_async
    def get_session(self, session_id):
        try:
            return AISession.objects.get(id=session_id, user=self.user)
        except AISession.DoesNotExist:
            return None

    @database_sync_to_async
    def get_sessions(self):
        return list(AISession.objects.filter(user=self.user).order_by('-updated_at'))

    @database_sync_to_async
    def save_message(self, session_id, role, content):
        return AIMessage.objects.create(
            session_id=session_id,
            role=role,
            content=content
        )

    @database_sync_to_async
    def get_recent_messages(self, session_id, limit=10):
        return list(AIMessage.objects.filter(session_id=session_id).order_by('created_at')[:limit])

    async def send_error(self, message):
        await self.send(text_data=json.dumps({
            'type': 'error',
            'message': message
        }))



class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.user = self.scope['user']
        if self.user.is_anonymous:
            await self.close()
            return

        # 用户个人频道：用于接收私聊和通知
        self.user_group_name = f'user_{self.user.id}'
        await self.channel_layer.group_add(
            self.user_group_name,
            self.channel_name
        )

        await self.accept()

        self.joined_group_names = []
        group_ids = await self.get_user_group_ids()
        for group_id in group_ids:
            group_name = f'group_{group_id}'
            await self.channel_layer.group_add(group_name, self.channel_name)
            self.joined_group_names.append(group_name)

        # 使用 Redis 计数器增加连接数
        counter_key = f"user_conn_count_{self.user.id}"
        count = cache.get(counter_key, 0)
        cache.set(counter_key, count + 1, timeout=None)

        # 只有第一个连接时通知好友上线
        if count == 0:
            await self.notify_friends_status(True)
            await self.update_user_online_status(True)

        # 发送离线消息
        await self.send_offline_messages()

    @database_sync_to_async
    def update_user_online_status(self, is_online):
        User.objects.filter(id=self.user.id).update(
            is_online=is_online,
            last_online=timezone.now() if not is_online else None
        )

    @database_sync_to_async
    def get_user_group_ids(self):
        return list(GroupMember.objects.filter(user=self.user).values_list('group_id', flat=True))

    async def disconnect(self, close_code):
        if hasattr(self, 'user') and self.user and not self.user.is_anonymous:
            # 离开个人频道
            await self.channel_layer.group_discard(
                self.user_group_name,
                self.channel_name
            )

            for group_name in getattr(self, 'joined_group_names', []):
                await self.channel_layer.group_discard(group_name, self.channel_name)

            # 使用 Redis 计数器减少连接数
            counter_key = f"user_conn_count_{self.user.id}"
            count = cache.get(counter_key, 1)
            new_count = max(0, count - 1)
            cache.set(counter_key, new_count, timeout=None)

            # 只有最后一个连接断开时通知好友下线
            if new_count == 0:
                await self.notify_friends_status(False)
                await self.update_user_online_status(False)

    async def receive(self, text_data):
        data = json.loads(text_data)
        msg_type = data.get('type')

        if msg_type == 'private_message':
            await self.handle_private_message(data)
        elif msg_type == 'group_message':
            await self.handle_group_message(data)
        elif msg_type == 'ping':
            await self.send(text_data=json.dumps({'type': 'pong'}))
        elif msg_type == 'read_receipt':
            await self.handle_read_receipt(data)
        else:
            await self.send(text_data=json.dumps({
                'type': 'error',
                'message': f'未知消息类型: {msg_type}'
            }))

    # ---------- 私聊消息处理 ----------
    async def handle_private_message(self, data):
        logger.info(
            f"处理私聊消息: 发送者={self.user.id}, 接收者={data.get('receiver_id')}, 类型={data.get('message_type')}")
        receiver_id = data.get('receiver_id')
        content = data.get('content')
        encrypted_key = data.get('encrypted_key', '')
        encrypted_keys = data.get('encrypted_keys') or {}
        iv = data.get('iv', '')
        message_type = data.get('message_type', 'text')
        client_msg_id = data.get('client_msg_id')

        if not receiver_id or not content:
            await self.send_error('缺少 receiver_id 或 content')
            return

        # 保存消息到数据库
        message = await self.save_private_message(receiver_id, content, encrypted_key, encrypted_keys, iv, message_type)
        logger.info(f"消息已保存: message_id={message.id}, 包含文件信息: file_url={getattr(message, 'file_url', None)}")

        # 发送给接收者（接收方需要解密）
        await self.channel_layer.group_send(
            f'user_{receiver_id}',
            {
                'type': 'private_message',
                'message': {
                    'id': str(message.id),
                    'sender_id': str(self.user.id),
                    'sender_nickname': self.user.nickname,
                    'receiver_id': receiver_id,
                    'content': content,
                    'encrypted_key': encrypted_key,
                    'encrypted_keys': encrypted_keys,
                    'iv': iv,
                    'message_type': message_type,
                    'timestamp': message.timestamp.isoformat(),
                }
            }
        )

        # 回执给发送者
        await self.send(text_data=json.dumps({
            'type': 'message_sent',
            'client_msg_id': client_msg_id,
            'message_id': str(message.id),
            'timestamp': message.timestamp.isoformat()
        }))

    @database_sync_to_async
    def save_private_message(self, receiver_id, content, encrypted_key='', encrypted_keys=None, iv='', message_type='text'):
        # 可选：验证 receiver 是否存在
        # receiver = User.objects.get(id=receiver_id)
        return ChatMessage.objects.create(
            sender=self.user,
            receiver_type='private',
            receiver_id=receiver_id,
            content=content,
            encrypted_key=encrypted_key,
            encrypted_keys=encrypted_keys or {},
            iv=iv,
            message_type=message_type
        )

    @database_sync_to_async
    def is_group_member(self, group_id):
        return GroupMember.objects.filter(group_id=group_id, user=self.user).exists()


    # ---------- 群聊消息处理 ----------
    async def handle_group_message(self, data):
        group_id = data.get('group_id')
        content = data.get('content')
        encrypted_keys = data.get('encrypted_keys')
        iv = data.get('iv')
        message_type = data.get('message_type', 'text')
        client_msg_id = data.get('client_msg_id')

        if not group_id or not content:
            await self.send_error('缺少 group_id 或 content')
            return

        # 检查用户是否在群中
        is_member = await self.is_group_member(group_id)
        if not is_member:
            await self.send_error('你不是该群成员')
            return

        # 保存消息
        message = await self.save_group_message(group_id, content, encrypted_keys, iv, message_type)

        member_ids = await self.get_group_member_ids(group_id)

        payload = {
            'type': 'group_message',
            'message': {
                'id': str(message.id),
                'sender_id': str(self.user.id),
                'sender_nickname': self.user.nickname,
                'group_id': group_id,
                'content': content,
                'encrypted_keys': encrypted_keys,
                'iv': iv,
                'message_type': message_type,
                'timestamp': message.timestamp.isoformat(),
            }
        }

        for member_id in member_ids:
            if str(member_id) == str(self.user.id):
                continue
            await self.channel_layer.group_send(f'user_{member_id}', payload)

        # 回执
        await self.send(text_data=json.dumps({
            'type': 'message_sent',
            'client_msg_id': client_msg_id,
            'message_id': str(message.id),
            'timestamp': message.timestamp.isoformat()
        }))

    @database_sync_to_async
    def get_group_member_ids(self, group_id):
        from groups.models import GroupMember
        return list(GroupMember.objects.filter(group_id=group_id).values_list('user_id', flat=True))

    @database_sync_to_async
    def save_group_message(self, group_id, content, encrypted_keys, iv, message_type):
        from chat_messages.models import ChatMessage
        return ChatMessage.objects.create(
            sender=self.user,
            receiver_type='group',
            receiver_id=group_id,
            content=content,
            encrypted_keys=encrypted_keys,  # 存入 JSONField
            iv=iv,
            message_type=message_type
        )

    # ---------- 已读回执 ----------
    async def handle_read_receipt(self, data):
        message_ids = data.get('message_ids', [])
        if message_ids:
            await self.mark_messages_read(message_ids)
            # 可选：通知发送者消息已读（需要知道发送者是谁）

    @database_sync_to_async
    def mark_messages_read(self, message_ids):
        ChatMessage.objects.filter(
            id__in=message_ids,
            receiver_type='private',
            receiver_id=self.user.id
        ).update(is_read=True)

    # ---------- 离线消息 ----------
    @database_sync_to_async
    def get_offline_messages(self):
        qs = ChatMessage.objects.filter(
            receiver_type='private',
            receiver_id=self.user.id,
            is_read=False
        ).select_related('sender').order_by('timestamp')
        result = []
        for msg in qs:
            result.append({
                'id': str(msg.id),
                'sender_id': str(msg.sender.id),
                'sender_nickname': msg.sender.nickname,
                'content': msg.content,
                'encrypted_key': msg.encrypted_key,
                'encrypted_keys': msg.encrypted_keys,
                'iv': msg.iv,
                'timestamp': msg.timestamp.isoformat(),
            })
        return result

    async def send_offline_messages(self):
        """用户连接时，推送所有未读私聊消息"""
        messages = await self.get_offline_messages()
        for msg in messages:
            await self.send(text_data=json.dumps({
                'type': 'private_message',
                'message': msg
            }))

    # ---------- 好友状态通知 ----------
    async def notify_friends_status(self, is_online):
        friend_ids = await self.get_friend_ids()
        for friend_id in friend_ids:
            await self.channel_layer.group_send(
                f'user_{friend_id}',
                {
                    'type': 'friend_status',
                    'user_id': str(self.user.id),
                    'is_online': is_online,
                    'nickname': self.user.nickname,
                }
            )

    @database_sync_to_async
    def get_friend_ids(self):
        friendships = Friendship.objects.filter(
            (models.Q(user1=self.user) | models.Q(user2=self.user)),
            status='accepted'
        )
        friend_ids = []
        for fs in friendships:
            if fs.user1 == self.user:
                friend_ids.append(str(fs.user2.id))
            else:
                friend_ids.append(str(fs.user1.id))
        return friend_ids

    # ---------- 频道层消息接收（这些方法由 group_send 触发）----------
    async def private_message(self, event):
        await self.send(text_data=json.dumps({
            'type': 'private_message',
            'message': event['message']
        }))

    async def group_message(self, event):
        await self.send(text_data=json.dumps({
            'type': 'group_message',
            'message': event['message']
        }))

    async def friend_status(self, event):
        await self.send(text_data=json.dumps({
            'type': 'friend_status',
            'user_id': event['user_id'],
            'is_online': event['is_online'],
            'nickname': event.get('nickname', '')
        }))

    async def friendship_update(self, event):
        await self.send(text_data=json.dumps({
            'type': 'friendship_update',
            'action': event.get('action', ''),
            'friendship_id': event.get('friendship_id', ''),
            'from_user_id': event.get('from_user_id', ''),
            'to_user_id': event.get('to_user_id', ''),
        }))

    async def group_member_update(self, event):
        action = event.get('action')
        group_id = event.get('group_id')
        user_id = event.get('user_id')
        
        # 动态加入/退出 Channel Group 层，避免需要重启客户端才能收发群消息
        if str(user_id) == str(self.user.id):
            group_name = f'group_{group_id}'
            if action == 'add':
                await self.channel_layer.group_add(group_name, self.channel_name)
                if not hasattr(self, 'joined_group_names'):
                    self.joined_group_names = []
                if group_name not in self.joined_group_names:
                    self.joined_group_names.append(group_name)
            elif action == 'remove':
                await self.channel_layer.group_discard(group_name, self.channel_name)
                if hasattr(self, 'joined_group_names') and group_name in self.joined_group_names:
                    self.joined_group_names.remove(group_name)

        await self.send(text_data=json.dumps({
            'type': 'group_member_update',
            'group_id': group_id,
            'action': action,
            'user_id': user_id,
            'role': event.get('role', '')
        }))

    async def group_update(self, event):
        await self.send(text_data=json.dumps({
            'type': 'group_update',
            'group_id': event.get('group_id'),
            'action': event.get('action', '')
        }))



    async def send_error(self, message):
        await self.send(text_data=json.dumps({
            'type': 'error',
            'message': message
        }))
