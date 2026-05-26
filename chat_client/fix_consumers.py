import json

with open(r'e:\biye\chat\chat_backend\ws\consumers.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Remove group_update and group_member_update from AIConsumer if they exist
old_str = '''    @database_sync_to_async
    def get_recent_messages(self, session_id, limit=10):
        return list(AIMessage.objects.filter(session_id=session_id).order_by('created_at')[:limit])

    async def group_update(self, event):
        await self.send(text_data=json.dumps({
            'type': 'group_update',
            'group_id': event.get('group_id'),
            'action': event.get('action', '')
        }))

    async def send_error(self, message):'''

new_str = '''    @database_sync_to_async
    def get_recent_messages(self, session_id, limit=10):
        return list(AIMessage.objects.filter(session_id=session_id).order_by('created_at')[:limit])

    async def send_error(self, message):'''

content = content.replace(old_str, new_str)

# Now check if ChatConsumer has send_error
if 'class ChatConsumer' in content:
    # Add group_update and group_member_update to ChatConsumer
    chat_methods = '''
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
        }))

    async def send_error(self, message):'''

    parts = content.split('class ChatConsumer(AsyncWebsocketConsumer):')
    if len(parts) > 1:
        chat_consumer_code = parts[1]
        # Look for send_error in ChatConsumer
        if '    async def send_error(self, message):' in chat_consumer_code:
            parts[1] = chat_consumer_code.replace('    async def send_error(self, message):', chat_methods)
            content = 'class ChatConsumer(AsyncWebsocketConsumer):'.join(parts)
        else:
            # Append it to the end of ChatConsumer
            content += chat_methods
            
with open(r'e:\biye\chat\chat_backend\ws\consumers.py', 'w', encoding='utf-8') as f:
    f.write(content)
print("done")
