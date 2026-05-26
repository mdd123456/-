"""
文件上传下载 API 视图
添加到 chat_backend/files/views.py
"""
import os
import uuid
import base64
import hashlib
import mimetypes
from datetime import datetime
import logging
from django.conf import settings
from django.http import FileResponse, HttpResponse
from django.utils import timezone
from django.db.models import F
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from chat_messages.models import ChatMessage
from groups.models import GroupMember
from .models import FileRecord
logger = logging.getLogger(__name__)

# 文件存储路径
FILE_STORAGE_PATH = os.path.join(settings.MEDIA_ROOT, 'chat_files')
os.makedirs(FILE_STORAGE_PATH, exist_ok=True)

# 允许的文件类型
ALLOWED_EXTENSIONS = {
    'image': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp', '.svg'],
    'document': ['.pdf', '.doc', '.docx', '.txt', '.md', '.rtf', '.xls', '.xlsx', '.ppt', '.pptx'],
    'audio': ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.m4a', '.wma'],
    'video': ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm'],
    'archive': ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2'],
    'other': ['.exe', '.msi', '.apk', '.ipa', '.deb', '.rpm']
}

# 最大文件大小 (100MB)
MAX_FILE_SIZE = 100 * 1024 * 1024


def get_file_type(extension: str) -> str:
    """根据扩展名获取文件类型"""
    ext = extension.lower()
    for file_type, extensions in ALLOWED_EXTENSIONS.items():
        if ext in extensions:
            return file_type
    return 'other'


def generate_file_id() -> str:
    """生成唯一的文件 ID"""
    return str(uuid.uuid4())


def save_file_to_storage(file_id: str, file_data: bytes, file_name: str) -> str:
    """
    保存文件到存储
    
    Args:
        file_id: 文件唯一 ID
        file_data: 文件二进制数据
        file_name: 原始文件名
        
    Returns:
        存储路径
    """
    # 按日期组织目录
    today = datetime.now().strftime('%Y/%m/%d')
    storage_dir = os.path.join(FILE_STORAGE_PATH, today)
    os.makedirs(storage_dir, exist_ok=True)
    
    # 生成存储文件名
    _, ext = os.path.splitext(file_name)
    storage_name = f"{file_id}{ext}"
    storage_path = os.path.join(storage_dir, storage_name)
    
    # 保存文件
    with open(storage_path, 'wb') as f:
        f.write(file_data)
    
    return storage_path


def read_file_from_storage(storage_path: str) -> bytes:
    """从存储读取文件"""
    with open(storage_path, 'rb') as f:
        return f.read()


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def upload_file(request):
    logger.info(f"文件上传请求: 用户={request.user.id}, 文件名={request.data.get('file_name')}")
    """
    上传文件
    
    POST /api/files/upload/
    
    请求参数:
    {
        "file_name": "example.pdf",
        "file_size": 1024000,
        "file_hash": "sha256_hash",
        "file_data": "base64_encoded_data",
        "receiver_id": "uuid",
        "receiver_type": "private" | "group",
        "is_encrypted": true,
        "encrypted_key": "base64_key",  # 可选
        "iv": "base64_iv"  # 可选
    }
    """
    try:
        data = request.data
        
        # 验证必填字段
        required_fields = ['file_name', 'file_size', 'file_data', 'receiver_id', 'receiver_type']
        for field in required_fields:
            if field not in data:
                return Response({
                    'success': False,
                    'message': f'缺少必填字段: {field}'
                }, status=status.HTTP_400_BAD_REQUEST)
        
        file_name = data['file_name']
        file_size = data['file_size']
        file_data_b64 = data['file_data']
        receiver_id = data['receiver_id']
        receiver_type = data['receiver_type']
        is_encrypted = data.get('is_encrypted', False)
        encrypted_key = data.get('encrypted_key', '')
        iv = data.get('iv', '')
        encrypted_keys = data.get('encrypted_keys') or {}

        if receiver_type not in ('private', 'group'):
            return Response({
                'success': False,
                'message': 'receiver_type 参数错误'
            }, status=status.HTTP_400_BAD_REQUEST)

        if receiver_type == 'group' and not isinstance(encrypted_keys, dict):
            return Response({
                'success': False,
                'message': 'encrypted_keys 参数错误'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # 验证文件大小
        if file_size > MAX_FILE_SIZE:
            return Response({
                'success': False,
                'message': f'文件大小超过限制 ({MAX_FILE_SIZE // 1024 // 1024}MB)'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # 验证文件类型
        _, ext = os.path.splitext(file_name)
        # 这里可以根据需要限制文件类型
        
        # 解码文件数据
        try:
            file_data = base64.b64decode(file_data_b64)
        except Exception:
            return Response({
                'success': False,
                'message': '文件数据格式错误'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # 验证文件大小
        if len(file_data) != file_size:
            return Response({
                'success': False,
                'message': '文件大小不匹配'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # 生成文件 ID
        file_id = generate_file_id()
        
        # 保存文件
        storage_path = save_file_to_storage(file_id, file_data, file_name)

        # 生成文件 URL
        file_url = f"/media/chat_files/{datetime.now().strftime('%Y/%m/%d')}/{file_id}{ext}"

        receiver_type_for_record = 'friend' if receiver_type == 'private' else receiver_type
        mime_type = mimetypes.guess_type(file_name)[0] or ''

        FileRecord.objects.create(
            file_name=file_name,
            file_size=file_size,
            file_hash=data.get('file_hash', ''),
            mime_type=mime_type,
            file_path=storage_path,
            sender=request.user,
            receiver_id=str(receiver_id),
            receiver_type=receiver_type_for_record,
            is_encrypted=is_encrypted,
            encrypted_key=encrypted_key if is_encrypted else '',
            encrypted_keys=encrypted_keys if is_encrypted else {},
            iv=iv if is_encrypted else '',
        )
        
        # 创建消息记录
        message = ChatMessage.objects.create(
            sender=request.user,
            receiver_type=receiver_type,
            receiver_id=receiver_id,
            message_type='file',
            content=file_name,  # 文件名作为内容
            encrypted_key=encrypted_key if is_encrypted else '',
            encrypted_keys=encrypted_keys if (is_encrypted and receiver_type == 'group') else {},
            iv=iv if is_encrypted else '',
            file_url=file_url,
            file_name=file_name,
            file_size=file_size
        )
        
        # 返回响应
        return Response({
            'success': True,
            'message': '文件上传成功',
            'data': {
                'file_id': str(message.id),
                'file_name': file_name,
                'file_size': file_size,
                'file_url': file_url,
                'is_encrypted': is_encrypted,
                'encrypted_keys': encrypted_keys if (is_encrypted and receiver_type == 'group') else {},
                'timestamp': message.timestamp.isoformat()
            }
        })
        
    except Exception as e:
        return Response({
            'success': False,
            'message': f'上传失败: {str(e)}'
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def download_file(request, file_id):
    """
    下载文件
    
    GET /api/files/download/<file_id>/
    """
    try:
        # 查找消息
        try:
            message = ChatMessage.objects.get(
                id=file_id,
                message_type='file',
                is_deleted=False
            )
        except ChatMessage.DoesNotExist:
            return Response({
                'success': False,
                'message': '文件不存在'
            }, status=status.HTTP_404_NOT_FOUND)
        
        # 验证权限（发送方或接收方/群成员）
        is_sender = message.sender == request.user
        is_receiver = False
        if message.receiver_type == 'private' or message.receiver_type == 'friend':
            is_receiver = str(message.receiver_id) == str(request.user.id)
        elif message.receiver_type == 'group':
            is_receiver = GroupMember.objects.filter(group_id=message.receiver_id, user=request.user).exists()
        
        if not (is_sender or is_receiver):
            return Response({
                'success': False,
                'message': '无权访问该文件'
            }, status=status.HTTP_403_FORBIDDEN)
        
        # 读取文件
        storage_path = os.path.join(settings.BASE_DIR, message.file_url.lstrip('/'))
        if not os.path.exists(storage_path):
            return Response({
                'success': False,
                'message': '文件已过期或已被删除'
            }, status=status.HTTP_404_NOT_FOUND)
        
        file_data = read_file_from_storage(storage_path)
        file_data_b64 = base64.b64encode(file_data).decode('utf-8')

        FileRecord.objects.filter(file_path=storage_path, is_deleted=False).update(
            downloaded_count=F('downloaded_count') + 1
        )
        
        return Response({
            'success': True,
            'message': '获取成功',
            'data': {
                'file_id': str(message.id),
                'file_name': message.file_name,
                'file_size': message.file_size,
                'file_data': file_data_b64,
                'is_encrypted': bool(message.encrypted_key or message.encrypted_keys),
                'encrypted_key': message.encrypted_key,
                'encrypted_keys': message.encrypted_keys,
                'iv': message.iv if message.iv else '',
                'timestamp': message.timestamp.isoformat()
            }
        })
        
    except Exception as e:
        return Response({
            'success': False,
            'message': f'下载失败: {str(e)}'
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_file_info(request, file_id):
    """
    获取文件信息（不下载内容）
    
    GET /api/files/info/<file_id>/
    """
    try:
        message = ChatMessage.objects.get(
            id=file_id,
            message_type='file',
            is_deleted=False
        )
        
        # 验证权限（发送方或接收方/群成员）
        is_sender = message.sender == request.user
        is_receiver = False
        if message.receiver_type == 'private' or message.receiver_type == 'friend':
            is_receiver = str(message.receiver_id) == str(request.user.id)
        elif message.receiver_type == 'group':
            is_receiver = GroupMember.objects.filter(group_id=message.receiver_id, user=request.user).exists()
        
        if not (is_sender or is_receiver):
            return Response({
                'success': False,
                'message': '无权访问该文件'
            }, status=status.HTTP_403_FORBIDDEN)
        
        return Response({
            'success': True,
            'data': {
                'file_id': str(message.id),
                'file_name': message.file_name,
                'file_size': message.file_size,
                'file_url': message.file_url,
                'is_encrypted': bool(message.encrypted_key or message.encrypted_keys),
                'sender_id': str(message.sender.id),
                'timestamp': message.timestamp.isoformat()
            }
        })
        
    except ChatMessage.DoesNotExist:
        return Response({
            'success': False,
            'message': '文件不存在'
        }, status=status.HTTP_404_NOT_FOUND)
    
    except Exception as e:
        return Response({
            'success': False,
            'message': f'获取失败: {str(e)}'
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_file(request, file_id):
    """
    删除文件
    
    DELETE /api/files/<file_id>/
    """
    try:
        message = ChatMessage.objects.get(
            id=file_id,
            message_type='file',
            sender=request.user,
            is_deleted=False
        )
        
        # 标记为删除
        message.is_deleted = True
        message.save()
        
        # 可选：实际删除文件
        # storage_path = os.path.join(settings.BASE_DIR, message.file_url.lstrip('/'))
        # if os.path.exists(storage_path):
        #     os.remove(storage_path)
        
        return Response({
            'success': True,
            'message': '文件已删除'
        })
        
    except ChatMessage.DoesNotExist:
        return Response({
            'success': False,
            'message': '文件不存在或无权删除'
        }, status=status.HTTP_404_NOT_FOUND)
    
    except Exception as e:
        return Response({
            'success': False,
            'message': f'删除失败: {str(e)}'
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
