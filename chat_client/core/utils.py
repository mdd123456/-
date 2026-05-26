import hashlib
from datetime import datetime

def md5(text):
    return hashlib.md5(text.encode()).hexdigest()

def format_datetime(dt_str):
    """将 ISO 格式时间转换为友好显示"""
    try:
        dt = datetime.fromisoformat(dt_str.replace('Z', '+00:00'))
        now = datetime.now(dt.tzinfo)
        delta = now - dt
        if delta.days > 0:
            return dt.strftime('%Y-%m-%d %H:%M')
        elif delta.seconds > 3600:
            return f"{delta.seconds // 3600}小时前"
        elif delta.seconds > 60:
            return f"{delta.seconds // 60}分钟前"
        else:
            return "刚刚"
    except:
        return dt_str

def generate_avatar_text(name):
    """根据昵称生成头像首字母"""
    if not name:
        return "?"
    return name[0].upper()