from django.urls import path
from . import views

urlpatterns = [
    # 用户搜索
    path('users/search/', views.search_users, name='search_users'),

    # 好友请求
    path('friends/requests/send/', views.send_friend_request, name='send_request'),
    path('friends/requests/pending/', views.pending_requests, name='pending_requests'),
    path('friends/requests/<uuid:friendship_id>/respond/', views.respond_friend_request, name='respond_request'),

    # 好友列表与管理
    path('friends/', views.friend_list, name='friend_list'),
    path('friends/<uuid:friend_id>/', views.delete_friend, name='delete_friend'),
]