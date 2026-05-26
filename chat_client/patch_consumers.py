import os

consumers_path = r'e:\biye\chat\chat_backend\ws\consumers.py'
with open(consumers_path, 'r', encoding='utf-8') as f:
    content = f.read()

old_str = """    async def group_member_update(self, event):
        await self.send(text_data=json.dumps({
            'type': 'group_member_update',
            'group_id': event['group_id'],
            'action': event['action'],
            'user_id': event['user_id'],
            'role': event.get('role', '')
        }))"""

new_str = """    async def group_member_update(self, event):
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
        }))"""

content = content.replace(old_str, new_str)

with open(consumers_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("consumers.py patched")
