import re
from rest_framework import serializers
from django.contrib.auth import authenticate

from .models import User, VerificationCode
from django.utils import timezone
import random


class RegisterSerializer(serializers.Serializer):
    """注册序列化器"""
    email = serializers.EmailField()
    nickname = serializers.CharField(max_length=50, min_length=2)
    password = serializers.CharField(min_length=6, write_only=True)
    code = serializers.CharField(max_length=6)
    public_key = serializers.CharField(required=False, allow_blank=True)  # 新增
    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError('该邮箱已被注册')
        return value

    def validate_code(self, value):
        # 验证码的具体验证在视图中执行，因为需要和邮箱、用途一起验证
        return value

    def create(self, validated_data):
        user = User.objects.create_user(
            email=validated_data['email'],
            nickname=validated_data['nickname'],
            password=validated_data['password']
        )
        return user


class LoginSerializer(serializers.Serializer):
    """登录序列化器"""
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        email = data.get('email')
        password = data.get('password')

        if email and password:
            user = authenticate(request=self.context.get('request'),
                                username=email, password=password)
            if not user:
                raise serializers.ValidationError('邮箱或密码错误')
            if not user.is_active:
                raise serializers.ValidationError('用户已被禁用')
        else:
            raise serializers.ValidationError('必须提供邮箱和密码')

        data['user'] = user
        return data


class UserInfoSerializer(serializers.ModelSerializer):
    """用户信息序列化器"""

    class Meta:
        model = User
        fields = ['id', 'email', 'nickname', 'avatar', 'is_online', 'last_online']
        read_only_fields = ['id', 'email', 'is_online', 'last_online']


class SendCodeSerializer(serializers.Serializer):
    """发送验证码序列化器"""
    email = serializers.EmailField()
    purpose = serializers.ChoiceField(choices=VerificationCode.PURPOSE_CHOICES)

    def validate_email(self, value):
        # 根据用途检查邮箱是否已存在
        purpose = self.initial_data.get('purpose')
        if purpose == 'register':
            if User.objects.filter(email=value).exists():
                raise serializers.ValidationError('该邮箱已被注册')
        elif purpose == 'reset_password':
            if not User.objects.filter(email=value).exists():
                raise serializers.ValidationError('该邮箱未注册')
        return value


class ResetPasswordSerializer(serializers.Serializer):
    email = serializers.EmailField()
    code = serializers.CharField(max_length=6)
    new_password = serializers.CharField(min_length=6, write_only=True)
    public_key = serializers.CharField(required=False, allow_blank=True)

    def validate_new_password(self, value):
        # 简单示例：至少包含一个字母和一个数字
        if not any(c.isalpha() for c in value):
            raise serializers.ValidationError('密码必须包含字母')
        if not any(c.isdigit() for c in value):
            raise serializers.ValidationError('密码必须包含数字')
        return value

    def validate(self, data):
        # 验证码有效性在视图中验证
        return data
