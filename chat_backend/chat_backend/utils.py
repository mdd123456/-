# chat_backend/utils.py
from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status
import logging

logger = logging.getLogger(__name__)

def custom_exception_handler(exc, context):
    """
    自定义 DRF 异常处理
    """
    # 先调用默认异常处理，获取标准响应
    response = exception_handler(exc, context)

    if response is not None:
        # DRF 已处理的异常，统一格式
        response.data = {
            'success': False,
            'message': response.data.get('detail') or '请求错误',
            'errors': response.data
        }
    else:
        # 未处理的异常（如数据库错误、代码异常）
        logger.error(f"未处理异常: {exc}", exc_info=True)
        response = Response(
            {'success': False, 'message': '服务器内部错误'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

    return response