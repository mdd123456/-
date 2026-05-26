# ai/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('sessions/', views.list_sessions, name='ai_sessions'),
    path('sessions/create/', views.create_session, name='ai_create_session'),
    path('sessions/<uuid:session_id>/', views.delete_session, name='ai_delete_session'),
    path('sessions/<uuid:session_id>/messages/', views.session_messages, name='ai_session_messages'),
]