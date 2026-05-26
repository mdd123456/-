import uuid
from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.utils import timezone
from datetime import timedelta


class UserManager(BaseUserManager):
    """自定义用户管理器，使用 email 作为唯一标识"""

    def create_user(self, email, nickname, password=None, **extra_fields):
        if not email:
            raise ValueError('邮箱必须填写')
        if not nickname:
            raise ValueError('昵称必须填写')

        email = self.normalize_email(email)
        user = self.model(email=email, nickname=nickname, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, nickname, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('超级用户必须设置 is_staff=True')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('超级用户必须设置 is_superuser=True')

        return self.create_user(email, nickname, password, **extra_fields)


class User(AbstractUser):
    """自定义用户模型"""
    username = None  # 移除 username 字段
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField('邮箱', unique=True)
    nickname = models.CharField('昵称', max_length=50)
    avatar = models.CharField('头像', max_length=255, default='https://api.multiavatar.com/default.png')
    is_online = models.BooleanField('是否在线', default=False)
    last_online = models.DateTimeField('最后在线时间', null=True, blank=True)

    USERNAME_FIELD = 'email'  # 登录字段
    REQUIRED_FIELDS = ['nickname']  # 创建超级用户时需要额外提供
    public_key = models.TextField('RSA公钥', blank=True, null=True, help_text='PEM格式')
    objects = UserManager()

    def __str__(self):
        return self.nickname

    class Meta:
        db_table = 'users_user'
        verbose_name = '用户'
        verbose_name_plural = '用户管理'


class VerificationCode(models.Model):
    """邮箱验证码"""
    PURPOSE_CHOICES = [
        ('register', '注册'),
        ('reset_password', '重置密码'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField('邮箱')
    code = models.CharField('验证码', max_length=6)
    purpose = models.CharField('用途', max_length=20, choices=PURPOSE_CHOICES)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    expires_at = models.DateTimeField('过期时间')
    is_used = models.BooleanField('是否已使用', default=False)

    def save(self, *args, **kwargs):
        if not self.expires_at:
            self.expires_at = timezone.now() + timedelta(minutes=5)
        super().save(*args, **kwargs)

    @property
    def is_valid(self):
        return not self.is_used and timezone.now() < self.expires_at

    class Meta:
        db_table = 'users_verificationcode'
        verbose_name = '验证码'
        verbose_name_plural = '验证码管理'
        indexes = [
            models.Index(fields=['email', 'purpose', '-created_at']),
        ]