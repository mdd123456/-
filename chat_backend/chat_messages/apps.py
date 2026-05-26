from django.apps import AppConfig


class MessagesConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'chat_messages'
    # 可选但推荐：显式指定 label，彻底避免和系统 messages 冲突
    label = 'chat_messages'
