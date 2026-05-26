import os
from django.core.asgi import get_asgi_application


os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'chat_backend.settings.development')

django_asgi_app = get_asgi_application()

from channels.routing import ProtocolTypeRouter, URLRouter
from channels.security.websocket import AllowedHostsOriginValidator
from django.urls import path
from ws.middleware import TokenAuthMiddleware
from ws import consumers

application = ProtocolTypeRouter({
    'http': django_asgi_app,
    'websocket': AllowedHostsOriginValidator(
        TokenAuthMiddleware(
            URLRouter([
                path('ws/chat/', consumers.ChatConsumer.as_asgi()),
                path('ws/ai/', consumers.AIConsumer.as_asgi()),  # AI 后续实现
            ])
        )
    ),
})