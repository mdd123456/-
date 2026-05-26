import os

views_path = r'e:\biye\chat\chat_backend\groups\views.py'
with open(views_path, 'r', encoding='utf-8') as f:
    content = f.read()

old_str = """    # 添加成员（默认角色为 member）
    GroupMember.objects.create(group=group, user=user, role='member')
    channel_layer = get_channel_layer()
    async_to_sync(channel_layer.group_send)(
        f'group_{group_id}',
        {
            'type': 'group_member_update',
            'action': 'add',
            'user_id': str(user_id),
            'group_id': str(group_id),
            'role': 'member'
        }
    )
    return Response({'success': True, 'message': '已添加成员'})"""

new_str = """    # 添加成员（默认角色为 member）
    GroupMember.objects.create(group=group, user=user, role='member')
    channel_layer = get_channel_layer()
    
    # 通知群里现有成员
    async_to_sync(channel_layer.group_send)(
        f'group_{group_id}',
        {
            'type': 'group_member_update',
            'action': 'add',
            'user_id': str(user_id),
            'group_id': str(group_id),
            'role': 'member'
        }
    )
    
    # 单独通知被拉入的新成员
    async_to_sync(channel_layer.group_send)(
        f'user_{user_id}',
        {
            'type': 'group_member_update',
            'action': 'add',
            'user_id': str(user_id),
            'group_id': str(group_id),
            'role': 'member'
        }
    )
    return Response({'success': True, 'message': '已添加成员'})"""

content = content.replace(old_str, new_str)

with open(views_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("views.py patched")
