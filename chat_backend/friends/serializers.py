from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.db.models import Q
from .models import Friendship

User = get_user_model()


class FriendRequestSerializer(serializers.ModelSerializer):
    sender_id = serializers.SerializerMethodField()
    sender_nickname = serializers.SerializerMethodField()
    sender_email = serializers.SerializerMethodField()
    sender_avatar = serializers.SerializerMethodField()
    created_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = Friendship
        fields = [
            'id', 'sender_id', 'sender_nickname', 'sender_email',
            'sender_avatar', 'created_at', 'status'
        ]

    def get_sender_id(self, obj):
        request = self.context.get('request')
        if request.user.id == obj.user1_id:
            return obj.user2_id
        return obj.user1_id

    def get_sender_nickname(self, obj):
        request = self.context.get('request')
        if request.user.id == obj.user1_id:
            return obj.user2.nickname
        return obj.user1.nickname

    def get_sender_email(self, obj):
        request = self.context.get('request')
        if request.user.id == obj.user1_id:
            return obj.user2.email
        return obj.user1.email

    def get_sender_avatar(self, obj):
        request = self.context.get('request')
        if request.user.id == obj.user1_id:
            return obj.user2.avatar
        return obj.user1.avatar

class FriendSerializer(serializers.ModelSerializer):
    """好友信息序列化器（用于好友列表）"""
    user_id = serializers.UUIDField(source='id')
    nickname = serializers.CharField()
    email = serializers.EmailField()
    avatar = serializers.CharField()
    is_online = serializers.BooleanField()
    last_online = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S', required=False)

    class Meta:
        model = User
        fields = ['user_id', 'nickname', 'email', 'avatar', 'is_online', 'last_online']


class SendFriendRequestSerializer(serializers.Serializer):
    """发送好友请求序列化器"""
    friend_id = serializers.UUIDField()

    def validate_friend_id(self, value):
        user = self.context['request'].user
        if str(user.id) == str(value):
            raise serializers.ValidationError('不能添加自己为好友')

        # 检查是否已是好友（任意方向）
        if Friendship.are_friends(user.id, value):
            raise serializers.ValidationError('已经是好友')

        # 检查是否存在任意方向的待处理或已拒绝关系
        friendship = Friendship.objects.filter(
            (Q(user1=user, user2=value) | Q(user1=value, user2=user))
        ).first()
        if friendship:
            if friendship.status == 'pending':
                raise serializers.ValidationError('好友请求已发送，请等待对方处理')
            elif friendship.status == 'accepted':
                raise serializers.ValidationError('已经是好友')
            # 如果状态是 rejected，允许重新发送，下面会覆盖

        return value


class RespondFriendRequestSerializer(serializers.Serializer):
    """处理好友请求序列化器"""
    action = serializers.ChoiceField(choices=['accept', 'reject'])