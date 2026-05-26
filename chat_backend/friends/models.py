import uuid
from django.db.models import Q
from django.db import models
from django.conf import settings
from django.utils import timezone


class Friendship(models.Model):
    """好友关系模型"""
    STATUS_CHOICES = [
        ('pending', '待确认'),
        ('accepted', '已接受'),
        ('rejected', '已拒绝'),
        ('blocked', '已屏蔽'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    # 注意：始终保证 user1_id < user2_id 避免重复关系
    user1 = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='friendships_sent',
        verbose_name='发起方'
    )
    user2 = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='friendships_received',
        verbose_name='接收方'
    )
    status = models.CharField('状态', max_length=10, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        db_table = 'friends_friendship'
        verbose_name = '好友关系'
        verbose_name_plural = '好友关系管理'
        # 注意：这里只约束了 (user1, user2) 的顺序唯一，但无法防止 (user2, user1)
        # 所以我们将在应用层检查唯一性
        constraints = [
            models.UniqueConstraint(fields=['user1', 'user2'], name='unique_friendship')
        ]
        indexes = [
            models.Index(fields=['user1', 'status']),
            models.Index(fields=['user2', 'status']),
        ]



    def save(self, *args, **kwargs):
        # 强制规范化
        if str(self.user1_id) > str(self.user2_id):
            self.user1_id, self.user2_id = self.user2_id, self.user1_id
        super().save(*args, **kwargs)

    @classmethod
    def are_friends(cls, user_a, user_b):
        return cls.objects.filter(
            Q(user1=user_a, user2=user_b) | Q(user1=user_b, user2=user_a),
            status='accepted'
        ).exists()

    @classmethod
    def get_pending_between(cls, user_a, user_b):
        """获取两个用户之间的待处理请求（任意方向）"""
        return cls.objects.filter(
            (models.Q(user1=user_a, user2=user_b) | models.Q(user1=user_b, user2=user_a)),
            status='pending'
        ).first()
    def __str__(self):
        return f"{self.user1.nickname} - {self.user2.nickname} ({self.get_status_display()})"