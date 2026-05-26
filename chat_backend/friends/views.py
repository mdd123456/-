import logging
from django.db import transaction
from django.db.models import Q
from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.contrib.auth import get_user_model

from .models import Friendship
from .serializers import (
    FriendRequestSerializer, FriendSerializer,
    SendFriendRequestSerializer, RespondFriendRequestSerializer
)

User = get_user_model()
logger = logging.getLogger(__name__)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def search_users(request):
    """搜索用户（用于添加好友）"""
    keyword = request.query_params.get('q', '').strip()
    if not keyword or len(keyword) < 2:
        return Response({
            'success': False,
            'message': '搜索关键词至少2个字符'
        }, status=status.HTTP_400_BAD_REQUEST)

    # 排除当前用户自己
    users = User.objects.filter(
        Q(nickname__icontains=keyword) | Q(email__icontains=keyword)
    ).exclude(id=request.user.id)[:20]

    # 序列化并附加好友状态
    result = []
    for user in users:
        is_friend = Friendship.are_friends(request.user.id, user.id)
        # 获取待处理请求方向（如果有）
        pending_from_me = Friendship.objects.filter(
            user1=request.user, user2=user, status='pending'
        ).exists()
        pending_from_them = Friendship.objects.filter(
            user1=user, user2=request.user, status='pending'
        ).exists()

        result.append({
            'user_id': user.id,
            'nickname': user.nickname,
            'email': user.email,
            'avatar': user.avatar,
            'is_online': user.is_online,
            'is_friend': is_friend,
            'request_sent': pending_from_me,
            'request_received': pending_from_them,
        })

    return Response({
        'success': True,
        'data': result
    })


@api_view(['POST'])
@permission_classes([IsAuthenticated])
@transaction.atomic
def send_friend_request(request):
    serializer = SendFriendRequestSerializer(data=request.data, context={'request': request})
    if not serializer.is_valid():
        return Response({'success': False, 'errors': serializer.errors}, status=400)

    friend_id = serializer.validated_data['friend_id']
    try:
        friend = User.objects.get(id=friend_id)
    except User.DoesNotExist:
        return Response({'success': False, 'message': '用户不存在'}, status=404)

    # 查找任意方向的关系
    existing = Friendship.objects.filter(
        Q(user1=request.user, user2=friend) | Q(user1=friend, user2=request.user)
    ).first()
    if existing:
        if existing.status == 'pending':
            return Response({'success': False, 'message': '好友请求已存在，请等待对方处理'})
        elif existing.status == 'accepted':
            return Response({'success': False, 'message': '已经是好友'})
        elif existing.status == 'rejected':
            # 如果之前被拒绝，删除旧记录（允许重新发送）
            existing.delete()

    # 创建新请求（模型 save 方法会自动规范化 user1/user2）
    friendship = Friendship.objects.create(
        user1=request.user,
        user2=friend,
        status='pending'
    )

    channel_layer = get_channel_layer()
    async_to_sync(channel_layer.group_send)(
        f'user_{friend.id}',
        {
            'type': 'friendship_update',
            'action': 'request_sent',
            'friendship_id': str(friendship.id),
            'from_user_id': str(request.user.id),
            'to_user_id': str(friend.id),
        }
    )
    async_to_sync(channel_layer.group_send)(
        f'user_{request.user.id}',
        {
            'type': 'friendship_update',
            'action': 'request_sent',
            'friendship_id': str(friendship.id),
            'from_user_id': str(request.user.id),
            'to_user_id': str(friend.id),
        }
    )

    return Response({
        'success': True,
        'message': '好友请求已发送',
        'data': {'friendship_id': friendship.id}
    })

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def pending_requests(request):
    # 查询所有与当前用户相关的pending关系（无论方向）
    friendships = Friendship.objects.filter(
        Q(user1=request.user) | Q(user2=request.user),
        status='pending'
    ).select_related('user1', 'user2')
    serializer = FriendRequestSerializer(friendships, many=True, context={'request': request})
    return Response({'success': True, 'data': serializer.data})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def respond_friend_request(request, friendship_id):
    try:
        # 查询与当前用户相关的待处理请求（无论方向）
        friendship = Friendship.objects.get(
            Q(id=friendship_id, user1=request.user) | Q(id=friendship_id, user2=request.user),
            status='pending'
        )
    except Friendship.DoesNotExist:
        return Response({'success': False, 'message': '好友请求不存在或已处理'}, status=404)

    serializer = RespondFriendRequestSerializer(data=request.data)
    if not serializer.is_valid():
        return Response({'success': False, 'errors': serializer.errors}, status=400)

    action = serializer.validated_data['action']
    friendship.status = 'accepted' if action == 'accept' else 'rejected'
    friendship.save()

    channel_layer = get_channel_layer()
    payload = {
        'type': 'friendship_update',
        'action': 'accepted' if action == 'accept' else 'rejected',
        'friendship_id': str(friendship.id),
        'from_user_id': str(friendship.user1.id),
        'to_user_id': str(friendship.user2.id),
    }
    async_to_sync(channel_layer.group_send)(f'user_{friendship.user1.id}', payload)
    async_to_sync(channel_layer.group_send)(f'user_{friendship.user2.id}', payload)

    return Response({'success': True, 'message': '已接受' if action == 'accept' else '已拒绝'})


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def friend_list(request):
    friendships = Friendship.objects.filter(
        Q(user1=request.user) | Q(user2=request.user),
        status='accepted'
    ).select_related('user1', 'user2')

    friends = []
    for fs in friendships:
        if fs.user1 == request.user:
            friends.append(fs.user2)
        else:
            friends.append(fs.user1)

    serializer = FriendSerializer(friends, many=True)
    return Response({'success': True, 'data': serializer.data})

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
@transaction.atomic
def delete_friend(request, friend_id):
    friendship = Friendship.objects.filter(
        (Q(user1=request.user, user2=friend_id) | Q(user1=friend_id, user2=request.user)),
        status='accepted'
    ).first()
    if not friendship:
        return Response({'success': False, 'message': '好友关系不存在'}, status=404)
    user1_id = friendship.user1_id
    user2_id = friendship.user2_id
    friendship.delete()

    channel_layer = get_channel_layer()
    payload = {
        'type': 'friendship_update',
        'action': 'deleted',
        'friendship_id': '',
        'from_user_id': str(user1_id),
        'to_user_id': str(user2_id),
    }
    async_to_sync(channel_layer.group_send)(f'user_{user1_id}', payload)
    async_to_sync(channel_layer.group_send)(f'user_{user2_id}', payload)

    return Response({'success': True, 'message': '已删除好友'})
