import os

with open(r'e:\biye\chat\chat_backend\groups\views.py', 'r', encoding='utf-8') as f:
    content = f.read()

old_str = '''@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_group(request):
    """创建群组"""
    serializer = GroupCreateSerializer(data=request.data, context={'request': request})
    if serializer.is_valid():
        group = serializer.save()
        return Response({
            'success': True,
            'message': '群组创建成功',
            'data': {'group_id': group.id}
        }, status=status.HTTP_201_CREATED)
    return Response({'success': False, 'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)'''

new_str = '''@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_group(request):
    """创建群组"""
    serializer = GroupCreateSerializer(data=request.data, context={'request': request})
    if serializer.is_valid():
        group = serializer.save()
        
        # 获取刚加入群组的成员（包括创建者）并通知他们
        channel_layer = get_channel_layer()
        for member in group.members.all():
            async_to_sync(channel_layer.group_send)(
                f'user_{member.user.id}',
                {
                    'type': 'group_update',
                    'action': 'create',
                    'group_id': str(group.id)
                }
            )
            
        return Response({
            'success': True,
            'message': '群组创建成功',
            'data': {'group_id': group.id}
        }, status=status.HTTP_201_CREATED)
    return Response({'success': False, 'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)'''

content = content.replace(old_str, new_str)

with open(r'e:\biye\chat\chat_backend\groups\views.py', 'w', encoding='utf-8') as f:
    f.write(content)
print("modified views.py")
