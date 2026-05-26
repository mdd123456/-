import os

views_path = r'e:\biye\chat\chat_backend\groups\views.py'
with open(views_path, 'r', encoding='utf-8') as f:
    content = f.read()

old_str = """    target_member.delete()
    channel_layer = get_channel_layer()
    async_to_sync(channel_layer.group_send)(
        f'group_{group_id}',
        {
            'type': 'group_member_update',
            'action': 'remove',  # ✅ 修改为 'remove'
            'user_id': str(user_id),
            'group_id': str(group_id),
            'role': target_member.role  # 可选：发送被移除成员的角色
        }
    )
    return Response({'success': True, 'message': '已移除成员'})"""

new_str = """    target_member.delete()
    channel_layer = get_channel_layer()
    async_to_sync(channel_layer.group_send)(
        f'group_{group_id}',
        {
            'type': 'group_member_update',
            'action': 'remove',  # ✅ 修改为 'remove'
            'user_id': str(user_id),
            'group_id': str(group_id),
            'role': target_member.role  # 可选：发送被移除成员的角色
        }
    )
    # 单独通知被踢出的成员
    async_to_sync(channel_layer.group_send)(
        f'user_{user_id}',
        {
            'type': 'group_member_update',
            'action': 'remove',
            'user_id': str(user_id),
            'group_id': str(group_id),
            'role': target_member.role
        }
    )
    return Response({'success': True, 'message': '已移除成员'})"""

content = content.replace(old_str, new_str)

with open(views_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("views.py remove_member patched")
