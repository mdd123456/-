from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
from django.contrib.auth import get_user_model
from .models import Friendship
from django.db import models
User = get_user_model()


def notify_friend_status(user_id, is_online):
    """
    通知用户的所有好友其在线状态变化
    """
    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        return

    # 获取用户的所有好友
    friendships = Friendship.objects.filter(
        (models.Q(user1_id=user_id) | models.Q(user2_id=user_id)),
        status='accepted'
    ).select_related('user1', 'user2')

    friend_ids = []
    for fs in friendships:
        if str(fs.user1_id) == str(user_id):
            friend_ids.append(str(fs.user2_id))
        else:
            friend_ids.append(str(fs.user1_id))

    if not friend_ids:
        return

    channel_layer = get_channel_layer()
    # 向每个好友的用户频道发送通知
    for friend_id in friend_ids:
        group_name = f'user_{friend_id}'
        async_to_sync(channel_layer.group_send)(
            group_name,
            {
                'type': 'friend_status_update',
                'friend_id': str(user_id),
                'is_online': is_online,
                'timestamp': str(user.last_online or user.last_login)
            }
        )