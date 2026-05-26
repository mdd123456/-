import json

with open(r'e:\biye\chat\chat_backend\ws\consumers.py', 'r', encoding='utf-8') as f:
    content = f.read()

# remove the duplicates that were added at the end
duplicate_str = '''
    async def group_update(self, event):
        await self.send(text_data=json.dumps({
            'type': 'group_update',
            'group_id': event.get('group_id'),
            'action': event.get('action', '')
        }))

    async def group_member_update(self, event):
        await self.send(text_data=json.dumps({
            'type': 'group_member_update',
            'action': event.get('action', ''),
            'user_id': event.get('user_id'),
            'group_id': event.get('group_id'),
            'role': event.get('role', '')
        }))'''

content = content.replace(duplicate_str, '')

with open(r'e:\biye\chat\chat_backend\ws\consumers.py', 'w', encoding='utf-8') as f:
    f.write(content)
print("cleaned")
