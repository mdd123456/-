from django.db import models
import uuid
from django.conf import settings
import json
class ChatMessage(models.Model):

    RECEIVER_TYPE_CHOICES = [
        ('private', '私聊'),
        ('group', '群聊'),
    ]
    MESSAGE_TYPE_CHOICES = [
        ('text', '文本'),
        ('image', '图片'),
        ('file', '文件'),
        ('system', '系统消息'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    sender = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='sent_messages')
    receiver_type = models.CharField(max_length=10, choices=RECEIVER_TYPE_CHOICES)
    receiver_id = models.UUIDField()  # 对方用户ID 或 群组ID
    message_type = models.CharField(max_length=10, choices=MESSAGE_TYPE_CHOICES, default='text')
    content = models.TextField()
    encrypted_key = models.TextField('加密的AES密钥', blank=True)  # Base64 编码
    encrypted_keys = models.JSONField('加密的AES密钥', default=dict, blank=True)  # 群聊用
    # 初始化向量（Base64编码），用于AES解密
    iv = models.TextField('初始化向量', blank=True, default='')

    # 加密算法标识（可选，便于未来扩展）
    encryption_algorithm = models.CharField('加密算法', max_length=20, default='AES-256-GCM')

    file_url = models.URLField(blank=True)
    file_name = models.CharField(max_length=255, blank=True)
    file_size = models.PositiveIntegerField(default=0)
    is_read = models.BooleanField('是否已读', default=False)
    timestamp = models.DateTimeField(auto_now_add=True)
    is_deleted = models.BooleanField(default=False)


    class Meta:
        db_table = 'messages_chatmessage'
        indexes = [
            models.Index(fields=['receiver_type', 'receiver_id', '-timestamp']),
        ]

# Create your models here.
