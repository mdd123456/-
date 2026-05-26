import logging

from django.conf import settings
from django.contrib.auth import get_user_model, authenticate
from django.core.cache import cache
from django.core.mail import send_mail
from django.db import transaction
from django.utils import timezone
from django_ratelimit.decorators import ratelimit
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken

from friends.models import Friendship
from groups.models import GroupMember
from .models import User, VerificationCode
from .serializers import (
    RegisterSerializer, UserInfoSerializer,
    SendCodeSerializer, ResetPasswordSerializer
)
from .utils import generate_verification_code, decrypt_rsa
from .tasks import send_verification_email_task

logger = logging.getLogger(__name__)
User = get_user_model()

@api_view(['GET'])
@permission_classes([AllowAny])
def get_server_public_key(request):
    """
    返回用于密码加密的服务器 RSA 公钥（PEM 格式）
    """
    return Response({
        'success': True,
        'public_key': settings.RSA_PUBLIC_KEY
    })


@api_view(['POST'])
@permission_classes([AllowAny])
def send_verification_code(request):
    """发送验证码（注册/找回密码）"""
    serializer = SendCodeSerializer(data=request.data)
    if not serializer.is_valid():
        return Response({'success': False, 'errors': serializer.errors},
                        status=status.HTTP_400_BAD_REQUEST)

    email = serializer.validated_data['email']
    purpose = serializer.validated_data['purpose']

    # 检查冷却时间（60秒）
    cooldown_key = f'code_cooldown_{email}_{purpose}'
    if cache.get(cooldown_key):
        return Response({
            'success': False,
            'message': '发送过于频繁，请60秒后再试'
        }, status=status.HTTP_429_TOO_MANY_REQUESTS)

    # 生成验证码
    code = generate_verification_code()

    # 删除该邮箱同用途的旧验证码（可选）
    VerificationCode.objects.filter(email=email, purpose=purpose, is_used=False).delete()

    # 创建新验证码
    VerificationCode.objects.create(
        email=email,
        code=code,
        purpose=purpose
    )

    # 设置冷却缓存
    cache.set(cooldown_key, True, 60)

    # 邮件内容准备
    subject = f'【Chat系统】{purpose}验证码'
    message = f'您的验证码是：{code}，该验证码5分钟内有效。'
    html_message = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <style>
            body {{ font-family: 'Microsoft YaHei', Arial, sans-serif; line-height: 1.6; color: #333; }}
            .container {{ max-width: 600px; margin: 0 auto; padding: 20px; background-color: #f9f9f9; }}
            .header {{ background-color: #2196F3; color: white; padding: 20px; text-align: center; }}
            .content {{ background-color: white; padding: 30px; border-radius: 5px; margin-top: 20px; }}
            .code {{ 
                font-size: 32px; 
                font-weight: bold; 
                color: #2196F3; 
                text-align: center; 
                margin: 20px 0; 
                letter-spacing: 5px;
            }}
            .footer {{ 
                margin-top: 30px; 
                padding-top: 20px; 
                border-top: 1px solid #eee; 
                color: #666; 
                font-size: 12px; 
                text-align: center; 
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>Chat系统验证码</h1>
            </div>
            <div class="content">
                <p>尊敬的用户，您好：</p>
                <p>您正在进行<strong>{'注册' if purpose == 'register' else '重置密码'}</strong>操作，验证码如下：</p>
                <div class="code">{code}</div>
                <p>验证码有效期为<strong>5分钟</strong>，请尽快完成操作。</p>
                <p>如果这不是您本人的操作，请忽略此邮件。</p>
                <p>感谢使用Chat系统！</p>
            </div>
            <div class="footer">
                <p>Chat系统团队</p>
                <p>{timezone.now().strftime('%Y年%m月%d日 %H:%M:%S')}</p>
            </div>
        </div>
    </body>
    </html>
    """

    recipient_list = [email]

    if settings.DEBUG:
        sent_ok = send_verification_email_task(
            subject=subject,
            message=message,
            recipient_list=recipient_list,
            html_message=html_message
        )
        if not sent_ok:
            return Response({
                'success': False,
                'message': '邮件发送失败，请检查邮箱配置或查看服务端日志',
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        return Response({
            'success': True,
            'message': '验证码已发送，请注意查收（有效期5分钟）',
        }, status=status.HTTP_200_OK)

    send_verification_email_task.delay(
        subject=subject,
        message=message,
        recipient_list=recipient_list,
        html_message=html_message
    )

    return Response({
        'success': True,
        'message': '验证码已提交发送，请注意查收（有效期5分钟）',
    }, status=status.HTTP_200_OK)



@api_view(['POST'])
@permission_classes([AllowAny])
@transaction.atomic
def register(request):
    """用户注册"""
    serializer = RegisterSerializer(data=request.data)
    if not serializer.is_valid():
        return Response({'success': False, 'errors': serializer.errors},
                        status=status.HTTP_400_BAD_REQUEST)

    email = serializer.validated_data['email']
    code = serializer.validated_data['code']

    # 验证验证码
    try:
        vcode = VerificationCode.objects.filter(
            email=email,
            code=code,
            purpose='register',
            is_used=False,
            expires_at__gt=timezone.now()
        ).latest('created_at')
    except VerificationCode.DoesNotExist:
        return Response({
            'success': False,
            'message': '验证码无效或已过期'
        }, status=status.HTTP_400_BAD_REQUEST)

    # 创建用户
    user = serializer.save()
    public_key = serializer.validated_data.get('public_key')
    if public_key:
        user.public_key = public_key
        user.save(update_fields=['public_key'])
    try:
        #ai_user = User.objects.get(email=constants.AI_USER_EMAIL)
        ai_user = User.objects.get(id='00000000-0000-0000-0000-000000000001')
        # 建立双向好友关系（状态直接为 accepted）
        u1, u2 = sorted([str(user.id), str(ai_user.id)])
        Friendship.objects.get_or_create(
            user1_id=u1,
            user2_id=u2,
            defaults={
                'status': 'accepted',
                'requester': ai_user  # 或设为 None
            }
        )
        logger.info(f'用户 {user.nickname} 自动添加 AI 助手为好友')
    except User.DoesNotExist:
        logger.warning('AI 用户不存在，请先运行 create_ai_user 命令')
    except Exception as e:
        logger.error(f'自动添加 AI 好友失败: {e}')
    # 标记验证码已使用
    vcode.is_used = True
    vcode.save()

    # 生成 JWT
    refresh = RefreshToken.for_user(user)
    access_token = str(refresh.access_token)

    # 返回用户信息 + token
    user_serializer = UserInfoSerializer(user)
    return Response({
        'success': True,
        'message': '注册成功',
        'data': {
            'user': user_serializer.data,
            'access': access_token,
            'refresh': str(refresh)
        }
    })


@api_view(['POST'])
@permission_classes([AllowAny])
@ratelimit(key='ip', rate='5/m', method='POST', block=True)
def login(request):
    email = request.data.get('email')
    if not email:
        return Response({'success': False, 'message': '邮箱不能为空'}, status=400)

    password = None
    encrypted_password = request.data.get('encrypted_password')
    if encrypted_password:
        try:
            password = decrypt_rsa(encrypted_password)
            logger.info(f"密码解密成功，用户: {email}")
        except Exception as e:
            logger.error(f"密码解密失败: {e}", exc_info=True)
            return Response({'success': False, 'message': f'密码解密失败: {str(e)}'}, status=400)
    else:
        password = request.data.get('password')
        if not password:
            return Response({'success': False, 'errors': {'password': ['该字段不能为 null。']}}, status=400)

    user = authenticate(request=request, username=email, password=password)
    if not user:
        logger.warning(f"登录失败：邮箱 {email} 密码错误")
        return Response({'success': False, 'message': '邮箱或密码错误'}, status=400)

    # 更新在线状态
    user.is_online = True
    user.last_online = timezone.now()
    user.save(update_fields=['is_online', 'last_online'])

    refresh = RefreshToken.for_user(user)
    access_token = str(refresh.access_token)

    user_serializer = UserInfoSerializer(user)
    return Response({
        'success': True,
        'message': '登录成功',
        'data': {
            'user': user_serializer.data,
            'access': access_token,
            'refresh': str(refresh)
        }
    })

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout(request):
    """登出（需要认证）"""
    try:
        # 可选：将当前用户的 refresh token 加入黑名单
        refresh_token = request.data.get('refresh')
        if refresh_token:
            token = RefreshToken(refresh_token)
            token.blacklist()
    except Exception as e:
        logger.error(f'登出时黑名单错误: {e}')

    # 更新用户在线状态
    user = request.user
    user.is_online = False
    user.last_online = timezone.now()
    user.save(update_fields=['is_online', 'last_online'])

    return Response({
        'success': True,
        'message': '已登出'
    })


@api_view(['POST'])
@permission_classes([AllowAny])
def reset_password(request):
    """找回密码 - 重置密码"""
    serializer = ResetPasswordSerializer(data=request.data)
    if not serializer.is_valid():
        return Response({'success': False, 'errors': serializer.errors},
                        status=status.HTTP_400_BAD_REQUEST)

    email = serializer.validated_data['email']
    code = serializer.validated_data['code']
    new_password = serializer.validated_data['new_password']
    public_key = serializer.validated_data.get('public_key', '')

    # 验证验证码
    try:
        vcode = VerificationCode.objects.filter(
            email=email,
            code=code,
            purpose='reset_password',
            is_used=False,
            expires_at__gt=timezone.now()
        ).latest('created_at')
    except VerificationCode.DoesNotExist:
        return Response({
            'success': False,
            'message': '验证码无效或已过期'
        }, status=status.HTTP_400_BAD_REQUEST)

    # 查找用户
    try:
        user = User.objects.get(email=email)
    except User.DoesNotExist:
        return Response({
            'success': False,
            'message': '用户不存在'
        }, status=status.HTTP_404_NOT_FOUND)

    # 设置新密码
    user.set_password(new_password)
    if public_key:
        user.public_key = public_key
    user.save()

    # 标记验证码已使用
    vcode.is_used = True
    vcode.save()

    return Response({
        'success': True,
        'message': '密码重置成功，请使用新密码登录'
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_current_user(request):
    """获取当前登录用户信息"""
    serializer = UserInfoSerializer(request.user)
    return Response({
        'success': True,
        'data': serializer.data
    })

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_public_key(request, user_id):
    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        return Response({'success': False, 'message': '用户不存在'}, status=404)

    if str(request.user.id) != str(user_id) and not Friendship.are_friends(request.user.id, user_id):
        my_group_ids = GroupMember.objects.filter(user=request.user).values_list('group_id', flat=True)
        shared_group = GroupMember.objects.filter(user_id=user_id, group_id__in=my_group_ids).exists()
        if not shared_group:
            return Response({'success': False, 'message': '无权限查看该用户公钥'}, status=403)

    if user.public_key:
        return Response({'success': True, 'public_key': user.public_key})
    else:
        return Response({'success': False, 'message': '该用户未设置公钥'}, status=404)
