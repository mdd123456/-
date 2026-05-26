# chat_messages/views.py
from django.db.models import Q
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import ChatMessage
from django.contrib.auth import get_user_model
from groups.models import GroupMember

User = get_user_model()

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_private_messages(request):
    """
    获取私聊历史消息
    参数：
        user1_id: 当前用户ID（可选，但建议由后端从 token 获取）
        user2_id: 对方用户ID
        before: 时间戳（ISO格式），用于翻页
        limit: 返回条数，默认50
    """
    # 从请求参数获取对方ID
    friend_id = request.query_params.get('user2_id')
    if not friend_id:
        return Response({'success': False, 'message': '缺少 user2_id 参数'}, status=400)

    try:
        friend = User.objects.get(id=friend_id)
    except User.DoesNotExist:
        return Response({'success': False, 'message': '用户不存在'}, status=404)

    # 查询条件：双方之间的私聊消息
    conditions = Q(sender=request.user, receiver_type='private', receiver_id=friend_id) | \
                 Q(sender=friend, receiver_type='private', receiver_id=request.user.id)

    messages = ChatMessage.objects.filter(conditions).order_by('-timestamp')

    # 翻页处理
    before = request.query_params.get('before')
    if before:
        messages = messages.filter(timestamp__lt=before)

    limit = int(request.query_params.get('limit', 50))
    messages = list(messages[:limit])
    messages.reverse()

    # 序列化（可以定义序列化器，这里简化直接构造列表）
    result = []
    for msg in messages:
        # 判断是否是当前用户发送的
        is_self = (msg.sender_id == request.user.id)
        result.append({
            'id': str(msg.id),
            'sender_id': str(msg.sender_id),
            'sender_nickname': msg.sender.nickname,
            'receiver_id': str(msg.receiver_id),  # 确保转换为字符串
            'content': msg.content,
            'encrypted_key': msg.encrypted_key,
            'encrypted_keys': msg.encrypted_keys,
            'iv': msg.iv,
            'message_type': msg.message_type,
            'file_url': msg.file_url,
            'file_name': msg.file_name,
            'file_size': msg.file_size,
            'timestamp': msg.timestamp.isoformat(),
            'is_self': is_self,
        })

    return Response({'success': True, 'data': result})

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_group_messages(request):
    """
    获取群聊历史消息
    参数：
        group_id: 群组ID
        before: 时间戳
        limit: 返回条数
    """
    group_id = request.query_params.get('group_id')
    if not group_id:
        return Response({'success': False, 'message': '缺少 group_id 参数'}, status=400)

    # 验证用户是否在群中
    if not GroupMember.objects.filter(group_id=group_id, user=request.user).exists():
        return Response({'success': False, 'message': '你不是群成员，无权查看'}, status=403)

    messages = ChatMessage.objects.filter(
        receiver_type='group',
        receiver_id=group_id
    ).order_by('-timestamp')

    before = request.query_params.get('before')
    if before:
        messages = messages.filter(timestamp__lt=before)

    limit = int(request.query_params.get('limit', 50))
    messages = list(messages[:limit])
    messages.reverse()

    result = []
    for msg in messages:
        result.append({
            'id': str(msg.id),
            'sender_id': str(msg.sender_id),
            'sender_nickname': msg.sender.nickname,
            'group_id': str(msg.receiver_id),  # 确保转换为字符串
            'content': msg.content,
            'encrypted_keys': msg.encrypted_keys,
            'iv': msg.iv,
            'message_type': msg.message_type,
            'file_url': msg.file_url,
            'file_name': msg.file_name,
            'file_size': msg.file_size,
            'timestamp': msg.timestamp.isoformat(),
        })

    return Response({'success': True, 'data': result})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def send_message(request):
    serializer = SendMessageSerializer(data=request.data)
    if not serializer.is_valid():
        return Response({'success': False, 'errors': serializer.errors}, status=400)

    data = serializer.validated_data

    # 创建消息记录
    message = ChatMessage.objects.create(
        sender=request.user,
        receiver_type=data['receiver_type'],
        receiver_id=data['receiver_id'],
        content=data['content'],
        encrypted_key=data.get('encrypted_key', ''),
        iv=data.get('iv', ''),
        message_type=data['message_type'],
        file_url=data.get('file_url', ''),
        file_name=data.get('file_name', ''),
        file_size=data.get('file_size', 0)
    )

    # 如果是私聊，可以通过 WebSocket 通知接收方（由 WebSocket 处理，或者这里触发）
    # 返回成功
    return Response({
        'success': True,
        'message': '消息已发送',
        'data': {
            'id': str(message.id),
            'timestamp': message.timestamp.isoformat()
        }
    })
