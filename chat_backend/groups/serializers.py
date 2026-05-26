from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Group, GroupMember

User = get_user_model()


class GroupMemberSerializer(serializers.ModelSerializer):
    """群成员信息序列化器"""
    user_id = serializers.UUIDField(source='user.id', read_only=True)
    nickname = serializers.CharField(source='user.nickname', read_only=True)
    avatar = serializers.CharField(source='user.avatar', read_only=True)
    is_online = serializers.BooleanField(source='user.is_online', read_only=True)

    class Meta:
        model = GroupMember
        fields = ['id', 'user_id', 'nickname', 'avatar', 'role', 'joined_at', 'is_online']


class GroupDetailSerializer(serializers.ModelSerializer):
    """群详情序列化器（包含成员列表）"""
    members = GroupMemberSerializer(many=True, read_only=True)
    member_count = serializers.IntegerField(source='members.count', read_only=True)
    is_owner = serializers.SerializerMethodField()
    is_admin = serializers.SerializerMethodField()

    class Meta:
        model = Group
        fields = [
            'id', 'name', 'avatar', 'owner_id', 'announcement', 'max_members',
            'created_at', 'updated_at', 'member_count', 'members', 'is_owner', 'is_admin'
        ]
        read_only_fields = ['id', 'owner_id', 'created_at', 'updated_at']

    def get_is_owner(self, obj):
        request = self.context.get('request')
        if request and request.user:
            return obj.owner_id == request.user.id
        return False

    def get_is_admin(self, obj):
        request = self.context.get('request')
        if request and request.user:
            return obj.members.filter(
                user=request.user,
                role__in=['owner', 'admin']
            ).exists()
        return False


class GroupCreateSerializer(serializers.ModelSerializer):
    """创建群组序列化器"""
    class Meta:
        model = Group
        fields = ['name', 'avatar', 'announcement', 'max_members']
        extra_kwargs = {
            'avatar': {'required': False},
            'announcement': {'required': False},
            'max_members': {'required': False}
        }

    def create(self, validated_data):
        request = self.context.get('request')
        group = Group.objects.create(
            owner=request.user,
            **validated_data
        )
        # 将创建者添加为群主成员
        GroupMember.objects.create(
            group=group,
            user=request.user,
            role='owner'
        )
        return group


class GroupUpdateSerializer(serializers.ModelSerializer):
    """更新群信息序列化器"""
    class Meta:
        model = Group
        fields = ['name', 'avatar', 'announcement', 'max_members']


class AddMemberSerializer(serializers.Serializer):
    """添加成员序列化器"""
    user_id = serializers.UUIDField()

    def validate_user_id(self, value):
        # 检查用户是否存在
        if not User.objects.filter(id=value).exists():
            raise serializers.ValidationError('用户不存在')
        return value


class UpdateMemberRoleSerializer(serializers.Serializer):
    """修改成员角色序列化器"""
    role = serializers.ChoiceField(choices=['admin', 'member'])  # 不能设为 owner