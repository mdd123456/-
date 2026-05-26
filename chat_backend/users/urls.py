from django.urls import path
from . import views

urlpatterns = [
    path('auth/send-code/', views.send_verification_code, name='send_code'),
    path('auth/register/', views.register, name='register'),
    path('auth/login/', views.login, name='login'),
    path('auth/logout/', views.logout, name='logout'),
    path('auth/reset-password/', views.reset_password, name='reset_password'),
    path('users/me/', views.get_current_user, name='current_user'),
    path('users/<uuid:user_id>/public-key/', views.get_public_key, name='public_key'),
    path('auth/server-public-key/', views.get_server_public_key, name='server_public_key'),
]