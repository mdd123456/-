# ai/views.py
import logging
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import AISession, AIMessage
from .serializers import AISessionSerializer, AIMessageSerializer  # 稍后创建

logger = logging.getLogger(__name__)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def list_sessions(request):
    """获取当前用户的所有 AI 会话"""
    sessions = AISession.objects.filter(user=request.user).order_by('-updated_at')
    serializer = AISessionSerializer(sessions, many=True)
    return Response({'success': True, 'data': serializer.data})

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_session(request):
    """创建新的 AI 会话"""
    title = request.data.get('title', '新对话')
    session = AISession.objects.create(user=request.user, title=title)
    serializer = AISessionSerializer(session)
    return Response({'success': True, 'data': serializer.data}, status=status.HTTP_201_CREATED)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_session(request, session_id):
    """删除指定的 AI 会话（及其所有消息）"""
    session = get_object_or_404(AISession, id=session_id, user=request.user)
    session.delete()
    return Response({'success': True, 'message': '会话已删除'})

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def session_messages(request, session_id):
    """获取指定会话的消息历史（分页）"""
    session = get_object_or_404(AISession, id=session_id, user=request.user)
    limit = int(request.GET.get('limit', 50))
    before = request.GET.get('before')  # ISO 时间戳
    messages = AIMessage.objects.filter(session=session).order_by('created_at')
    if before:
        messages = messages.filter(created_at__lt=before)
    messages = messages[:limit]
    serializer = AIMessageSerializer(messages, many=True)
    return Response({'success': True, 'data': serializer.data})