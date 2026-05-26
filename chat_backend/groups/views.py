import logging
from django.db import transaction
from django.db.models import Q
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Group, GroupMember
from .serializers import (
    GroupCreateSerializer, GroupDetailSerializer, GroupUpdateSerializer,
    AddMemberSerializer, UpdateMemberRoleSerializer, GroupMemberSerializer
)
from django.contrib.auth import get_user_model
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync

User = get_user_model()
logger = logging.getLogger(__name__)


@api_view(['POST'])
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
    return Response({'success': False, 'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_groups(request):
    """获取当前用户加入的所有群组"""
    memberships = GroupMember.objects.filter(user=request.user).select_related('group').order_by('-joined_at')
    groups = [m.group for m in memberships]
    # 简单返回列表，也可以序列化更多信息
    data = [{
        'id': g.id,
        'name': g.name,
        'avatar': g.avatar,
        'member_count': g.members.count(),
        'role': memberships[i].role,
        'last_read_time': memberships[i].last_read_time
    } for i, g in enumerate(groups)]
    return Response({'success': True, 'data': data})


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def group_detail(request, group_id):
    """获取群详情（包含成员列表）"""
    try:
        group = Group.objects.prefetch_related('members__user').get(id=group_id)
    except Group.DoesNotExist:
        return Response({'success': False, 'message': '群组不存在'}, status=status.HTTP_404_NOT_FOUND)

    # 检查当前用户是否在群中
    if not group.members.filter(user=request.user).exists():
        return Response({'success': False, 'message': '你不是该群成员'}, status=status.HTTP_403_FORBIDDEN)

    serializer = GroupDetailSerializer(group, context={'request': request})
    return Response({'success': True, 'data': serializer.data})


@api_view(['PUT', 'PATCH'])
@permission_classes([IsAuthenticated])
def update_group(request, group_id):
    """更新群信息（仅群主或管理员）"""
    try:
        group = Group.objects.get(id=group_id)
    except Group.DoesNotExist:
        return Response({'success': False, 'message': '群组不存在'}, status=status.HTTP_404_NOT_FOUND)

    # 权限检查：必须是群主或管理员
    if not group.members.filter(user=request.user, role__in=['owner', 'admin']).exists():
        return Response({'success': False, 'message': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

    serializer = GroupUpdateSerializer(group, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        channel_layer = get_channel_layer()
        async_to_sync(channel_layer.group_send)(
            f'group_{group_id}',
            {
                'type': 'group_update',
                'action': 'update',
                'group_id': str(group_id)
            }
        )
        return Response({'success': True, 'message': '群信息更新成功'})
    return Response({'success': False, 'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def disband_group(request, group_id):
    """解散群组（仅群主）"""
    try:
        group = Group.objects.get(id=group_id)
    except Group.DoesNotExist:
        return Response({'success': False, 'message': '群组不存在'}, status=status.HTTP_404_NOT_FOUND)

    if group.owner_id != request.user.id:
        return Response({'success': False, 'message': '只有群主可以解散群组'}, status=status.HTTP_403_FORBIDDEN)

    channel_layer = get_channel_layer()
    async_to_sync(channel_layer.group_send)(
        f'group_{group_id}',
        {
            'type': 'group_update',
            'action': 'disband',
            'group_id': str(group_id)
        }
    )
    group.delete()
    return Response({'success': True, 'message': '群组已解散'})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def add_member(request, group_id):
    """添加成员（群主/管理员）"""
    try:
        group = Group.objects.get(id=group_id)
    except Group.DoesNotExist:
        return Response({'success': False, 'message': '群组不存在'}, status=status.HTTP_404_NOT_FOUND)

    # 权限检查
    if not group.members.filter(user=request.user, role__in=['owner', 'admin']).exists():
        return Response({'success': False, 'message': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

    serializer = AddMemberSerializer(data=request.data)
    if not serializer.is_valid():
        return Response({'success': False, 'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

    user_id = serializer.validated_data['user_id']
    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        return Response({'success': False, 'message': '用户不存在'}, status=status.HTTP_404_NOT_FOUND)

    # 检查用户是否已在群中
    if group.members.filter(user=user).exists():
        return Response({'success': False, 'message': '用户已经是群成员'}, status=status.HTTP_400_BAD_REQUEST)

    # 检查人数上限
    if group.members.count() >= group.max_members:
        return Response({'success': False, 'message': '群成员已满'}, status=status.HTTP_400_BAD_REQUEST)

    # 添加成员（默认角色为 member）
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
    return Response({'success': True, 'message': '已添加成员'})


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def remove_member(request, group_id, user_id):
    """移除成员（群主/管理员可移除普通成员，群主可移除管理员）"""
    try:
        group = Group.objects.get(id=group_id)
    except Group.DoesNotExist:
        return Response({'success': False, 'message': '群组不存在'}, status=status.HTTP_404_NOT_FOUND)

    # 获取要移除的成员记录
    try:
        target_member = group.members.get(user_id=user_id)
    except GroupMember.DoesNotExist:
        return Response({'success': False, 'message': '该用户不是群成员'}, status=status.HTTP_404_NOT_FOUND)

    # 不能移除自己（除非是退出群，有单独接口）
    if str(user_id) == str(request.user.id):
        return Response({'success': False, 'message': '不能使用此接口移除自己，请使用退出群接口'}, status=status.HTTP_400_BAD_REQUEST)

    # 权限检查
    current_member = group.members.filter(user=request.user).first()
    if not current_member:
        return Response({'success': False, 'message': '你不是群成员'}, status=status.HTTP_403_FORBIDDEN)

    # 群主可以移除任何人；管理员只能移除普通成员
    if current_member.role == 'owner':
        pass  # 群主有全部权限
    elif current_member.role == 'admin':
        if target_member.role not in ['member']:
            return Response({'success': False, 'message': '管理员不能移除管理员或群主'}, status=status.HTTP_403_FORBIDDEN)
    else:
        return Response({'success': False, 'message': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

    target_member.delete()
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
    return Response({'success': True, 'message': '已移除成员'})


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_member_role(request, group_id, user_id):
    """修改成员角色（群主可设置管理员，管理员可设置普通成员？这里简化：仅群主可设置管理员）"""
    try:
        group = Group.objects.get(id=group_id)
    except Group.DoesNotExist:
        return Response({'success': False, 'message': '群组不存在'}, status=status.HTTP_404_NOT_FOUND)

    # 仅群主可操作
    if group.owner_id != request.user.id:
        return Response({'success': False, 'message': '仅群主可修改成员角色'}, status=status.HTTP_403_FORBIDDEN)

    # 获取目标成员
    try:
        target_member = group.members.get(user_id=user_id)
    except GroupMember.DoesNotExist:
        return Response({'success': False, 'message': '该用户不是群成员'}, status=status.HTTP_404_NOT_FOUND)

    serializer = UpdateMemberRoleSerializer(data=request.data)
    if not serializer.is_valid():
        return Response({'success': False, 'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

    new_role = serializer.validated_data['role']
    if new_role == 'owner':
        return Response({'success': False, 'message': '不能直接设置为群主'}, status=status.HTTP_400_BAD_REQUEST)

    # 不能修改群主自己的角色（虽然群主不会在这里出现，因为 user_id != owner_id 但以防万一）
    if str(user_id) == str(group.owner_id):
        return Response({'success': False, 'message': '不能修改群主的角色'}, status=status.HTTP_400_BAD_REQUEST)

    target_member.role = new_role
    target_member.save()
    channel_layer = get_channel_layer()
    async_to_sync(channel_layer.group_send)(
        f'group_{group_id}',
        {
            'type': 'group_member_update',
            'action': 'update',  # ✅ 修改为 'update'
            'user_id': str(user_id),
            'group_id': str(group_id),
            'role': new_role  # 发送新角色
        }
    )
    return Response({'success': True, 'message': f'已设置为{target_member.get_role_display()}'})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def leave_group(request, group_id):
    """退出群聊"""
    try:
        group = Group.objects.get(id=group_id)
    except Group.DoesNotExist:
        return Response({'success': False, 'message': '群组不存在'}, status=status.HTTP_404_NOT_FOUND)

    try:
        membership = group.members.get(user=request.user)
    except GroupMember.DoesNotExist:
        return Response({'success': False, 'message': '你不是群成员'}, status=status.HTTP_400_BAD_REQUEST)

    if membership.role == 'owner':
        return Response({'success': False, 'message': '群主不能退出群，请先转让群主或解散群'}, status=status.HTTP_400_BAD_REQUEST)

    membership.delete()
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
    return Response({'success': True, 'message': '已退出群聊'})