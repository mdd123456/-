import uuid
from django.db import models
from django.conf import settings
from django.utils import timezone

class Group(models.Model):
    """群组模型"""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField('群名称', max_length=100)
    avatar = models.CharField('群头像', max_length=255, blank=True, 
                              default='https://api.multiavatar.com/group_default.png')
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='members',
        verbose_name='群主'
    )
    announcement = models.TextField('群公告', blank=True)
    max_members = models.PositiveIntegerField('最大成员数', default=200)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        db_table = 'groups_group'
        verbose_name = '群组'
        verbose_name_plural = '群组管理'
        ordering = ['-created_at']

    def __str__(self):
        return self.name


class GroupMember(models.Model):
    """群成员模型"""
    ROLE_CHOICES = [
        ('owner', '群主'),
        ('admin', '管理员'),
        ('member', '普通成员'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name='members')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='group_memberships')
    role = models.CharField('角色', max_length=10, choices=ROLE_CHOICES, default='member')
    joined_at = models.DateTimeField('加入时间', auto_now_add=True)
    last_read_time = models.DateTimeField('最后阅读时间', default=timezone.now)  # 用于未读计数

    class Meta:
        db_table = 'groups_groupmember'
        verbose_name = '群成员'
        verbose_name_plural = '群成员管理'
        unique_together = [['group', 'user']]  # 一个用户在同一个群只能有一条记录
        indexes = [
            models.Index(fields=['group', 'role']),
            models.Index(fields=['user']),
        ]

    def __str__(self):
        return f"{self.user.nickname} 在 {self.group.name} 中是 {self.get_role_display()}"