# chat_messages/serializers.py
from rest_framework import serializers
from .models import ChatMessage
from django.contrib.auth import get_user_model

User = get_user_model()

class SendMessageSerializer(serializers.Serializer):
    receiver_type = serializers.ChoiceField(choices=['private', 'group'])
    receiver_id = serializers.UUIDField()
    content = serializers.CharField()  # 加密后的消息内容
    encrypted_key = serializers.CharField(required=False, allow_blank=True)
    iv = serializers.CharField(required=False, allow_blank=True)
    message_type = serializers.ChoiceField(choices=['text', 'image', 'file'], default='text')
    file_url = serializers.URLField(required=False, allow_blank=True)
    file_name = serializers.CharField(required=False, allow_blank=True)
    file_size = serializers.IntegerField(required=False, default=0)

    def validate(self, data):
        # 根据 receiver_type 进行权限验证（略）
        return data