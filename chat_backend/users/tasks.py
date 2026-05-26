from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
import logging

logger = logging.getLogger(__name__)

@shared_task
def send_verification_email_task(subject, message, recipient_list, html_message=None):
    """
    异步发送验证码邮件
    """
    try:
        sent_count = send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=recipient_list,
            html_message=html_message,
            fail_silently=False,
        )
        logger.info(f"✅ 邮件发送成功: to={recipient_list}, sent_count={sent_count}")
        return sent_count > 0
    except Exception as e:
        logger.error(f"❌ 邮件发送失败: to={recipient_list}, error={e}")
        return False
