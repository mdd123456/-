import httpx
import json
import logging
from django.conf import settings
from decouple import config

logger = logging.getLogger(__name__)

# DeepSeek API 配置（建议放在 settings 中）
DEEPSEEK_API_KEY = config('DEEPSEEK_API_KEY', default='')
DEEPSEEK_API_URL = config('DEEPSEEK_API_URL', default='https://api.deepseek.com/v1/chat/completions')
DEEPSEEK_MODEL = config('DEEPSEEK_MODEL', default='deepseek-chat')
async def call_deepseek_stream(messages, on_chunk):
    """
    流式调用 DeepSeek API
    - messages: list of dict [{"role": "user", "content": "..."}, ...]
    - on_chunk: 异步回调函数，接收文本块
    """
    if not DEEPSEEK_API_KEY:
        await on_chunk('【错误】未配置 DEEPSEEK_API_KEY')
        return
    headers = {
        'Authorization': f'Bearer {DEEPSEEK_API_KEY}',
        'Content-Type': 'application/json',
    }
    payload = {
        'model': DEEPSEEK_MODEL,
        'messages': messages,
        'stream': True,
    }
    try:
        async with httpx.AsyncClient(timeout=60) as client:
            async with client.stream('POST', DEEPSEEK_API_URL, json=payload, headers=headers) as response:
                response.raise_for_status()
                async for line in response.aiter_lines():
                    if line.startswith('data: '):
                        data = line[6:]
                        if data == '[DONE]':
                            break
                        try:
                            chunk = json.loads(data)
                            delta = chunk['choices'][0]['delta']
                            content = delta.get('content', '')
                            if content:
                                await on_chunk(content)
                        except Exception as e:
                            logger.error(f'解析流数据出错: {e}')
    except Exception as e:
        logger.error(f'DeepSeek API 调用失败: {e}')
        await on_chunk(f'【错误】{str(e)}')
