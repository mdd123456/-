import uuid
from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class FileRecord(models.Model):
    """文件记录模型"""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # 文件信息
    file_name = models.CharField(max_length=255, verbose_name='文件名')
    file_size = models.BigIntegerField(verbose_name='文件大小（字节）')
    file_hash = models.CharField(max_length=64, verbose_name='文件哈希')
    mime_type = models.CharField(max_length=100, verbose_name='MIME类型', blank=True)
    encrypted_keys = models.JSONField('加密密钥字典', default=dict, blank=True)
    # 文件存储
    file_path = models.CharField(max_length=500, verbose_name='文件路径')
    
    # 发送者和接收者
    sender = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name='sent_files',
        verbose_name='发送者'
    )
    receiver_id = models.CharField(max_length=36, verbose_name='接收者ID')
    receiver_type = models.CharField(
        max_length=10, 
        choices=[('friend', '好友'), ('group', '群组')],
        verbose_name='接收者类型'
    )
    
    # 加密信息
    is_encrypted = models.BooleanField(default=False, verbose_name='是否加密')
    encrypted_key = models.TextField(blank=True, verbose_name='加密密钥（RSA加密后的AES密钥）')
    iv = models.CharField(max_length=32, blank=True, verbose_name='初始化向量')
    
    # 状态
    is_deleted = models.BooleanField(default=False, verbose_name='是否删除')
    downloaded_count = models.IntegerField(default=0, verbose_name='下载次数')
    
    # 时间戳
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        db_table = 'file_records'
        ordering = ['-created_at']
        verbose_name = '文件记录'
        verbose_name_plural = '文件记录'
    
    def __str__(self):
        return f"{self.file_name} ({self.file_size} bytes)"
    
    def to_dict(self):
        """转换为字典"""
        return {
            'id': str(self.id),
            'file_name': self.file_name,
            'file_size': self.file_size,
            'file_hash': self.file_hash,
            'mime_type': self.mime_type,
            'sender_id': str(self.sender_id),
            'receiver_id': self.receiver_id,
            'receiver_type': self.receiver_type,
            'is_encrypted': self.is_encrypted,
            'encrypted_key': self.encrypted_key if self.is_encrypted else '',
            'iv': self.iv if self.is_encrypted else '',
            'created_at': self.created_at.isoformat(),
            'downloaded_count': self.downloaded_count
        }
