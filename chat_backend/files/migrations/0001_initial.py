# Generated manually for file records

from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion
import uuid


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='FileRecord',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('file_name', models.CharField(max_length=255, verbose_name='文件名')),
                ('file_size', models.BigIntegerField(verbose_name='文件大小（字节）')),
                ('file_hash', models.CharField(max_length=64, verbose_name='文件哈希')),
                ('mime_type', models.CharField(blank=True, max_length=100, verbose_name='MIME类型')),
                ('file_path', models.CharField(max_length=500, verbose_name='文件路径')),
                ('receiver_id', models.CharField(max_length=36, verbose_name='接收者ID')),
                ('receiver_type', models.CharField(choices=[('friend', '好友'), ('group', '群组')], max_length=10, verbose_name='接收者类型')),
                ('is_encrypted', models.BooleanField(default=False, verbose_name='是否加密')),
                ('encrypted_key', models.TextField(blank=True, verbose_name='加密密钥（RSA加密后的AES密钥）')),
                ('iv', models.CharField(blank=True, max_length=32, verbose_name='初始化向量')),
                ('is_deleted', models.BooleanField(default=False, verbose_name='是否删除')),
                ('downloaded_count', models.IntegerField(default=0, verbose_name='下载次数')),
                ('created_at', models.DateTimeField(auto_now_add=True, verbose_name='创建时间')),
                ('updated_at', models.DateTimeField(auto_now=True, verbose_name='更新时间')),
                ('sender', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='sent_files', to=settings.AUTH_USER_MODEL, verbose_name='发送者')),
            ],
            options={
                'verbose_name': '文件记录',
                'verbose_name_plural': '文件记录',
                'db_table': 'file_records',
                'ordering': ['-created_at'],
            },
        ),
    ]
