from django.urls import path
from . import views


urlpatterns = [
    path('messages/private/', views.get_private_messages, name='private_messages'),
    path('messages/group/', views.get_group_messages, name='group_messages'),
    # 其他消息相关接口
]