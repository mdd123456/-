import os

views_path = r'e:\biye\chat\chat_backend\groups\views.py'
with open(views_path, 'r', encoding='utf-8') as f:
    content = f.read()

old_str = """    membership.delete()
    channel_layer = get_channel_layer()
    async_to_sync(channel_layer.group_send)(
        f'group_{group_id}',
        {
            'type': 'group_member_update',
            'action': 'remove',  # ✅ 修改为 'remove'
            'user_id': str(request.user.id),
            'group_id': str(group_id),
            'role': membership.role  # 可选
        }
    )
    return Response({'success': True, 'message': '已退出群聊'})"""

new_str = """    membership.delete()
    channel_layer = get_channel_layer()
    async_to_sync(channel_layer.group_send)(
        f'group_{group_id}',
        {
            'type': 'group_member_update',
            'action': 'remove',  # ✅ 修改为 'remove'
            'user_id': str(request.user.id),
            'group_id': str(group_id),
            'role': membership.role  # 可选
        }
    )
    # 通知退群者本人
    async_to_sync(channel_layer.group_send)(
        f'user_{request.user.id}',
        {
            'type': 'group_member_update',
            'action': 'remove',
            'user_id': str(request.user.id),
            'group_id': str(group_id),
            'role': membership.role
        }
    )
    return Response({'success': True, 'message': '已退出群聊'})"""

content = content.replace(old_str, new_str)

with open(views_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("views.py leave_group patched")
