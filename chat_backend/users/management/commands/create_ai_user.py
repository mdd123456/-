from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import make_password
from friends.models import Friendship
import uuid

User = get_user_model()


class Command(BaseCommand):
    help = '创建AI助手用户，并确保其存在'

    def handle(self, *args, **options):
        ai_email = 'ai@chat.system'
        ai_nickname = 'DeepSeek 助手'
        ai_id = uuid.UUID('00000000-0000-0000-0000-000000000001')

        user, created = User.objects.get_or_create(
            id=ai_id,
            defaults={
                'email': ai_email,
                'nickname': ai_nickname,
                'password': make_password('123456'),  # 无法登录
                'is_active': True,
                'is_staff': False,
                'is_superuser': False,
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f'✅ AI 用户创建成功: {ai_nickname}'))
        else:
            self.stdout.write(f'ℹ️ AI 用户已存在')