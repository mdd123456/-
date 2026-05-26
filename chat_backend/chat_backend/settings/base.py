import os
from pathlib import Path
from decouple import config
import base64

BASE_DIR = Path(__file__).resolve().parent.parent.parent

RSA_PRIVATE_KEY_PATH = os.environ.get('RSA_PRIVATE_KEY_PATH')
if RSA_PRIVATE_KEY_PATH and os.path.exists(RSA_PRIVATE_KEY_PATH):
    with open(RSA_PRIVATE_KEY_PATH, 'r') as f:
        RSA_PRIVATE_KEY = f.read()
else:
    # 开发时从项目根目录读取（作为后备）
    with open(os.path.join(BASE_DIR, 'private.pem'), 'r') as f:
        RSA_PRIVATE_KEY = f.read()

RSA_PUBLIC_KEY = '''-----BEGIN PUBLIC KEY-----
MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAoRaO29Y4zAYW20bBSQAl
VAJtQorf5yHjwstMgvtpmB0roXDiXp04QTXqg8D7OKjiQjWqDtOjfgJjUJTkukd/
AhNX/xDjAC3FEAj7luM4lcnfkiOey4EdDQuFTAPX+ayrJhySaGK6m6J7pV3chotN
1zGjwvKy5ekjF1mIH7Eg62C/9bdQtnbxnmvMWtYDoAtxqgvuR88z/3DYxLZvwIyX
jwCITbGblq1ft+ZFUg43FXI/I64GTDdbDaYsXe/S3SawTVhhlsTlugIphBEUaz0C
fEU24K3v5Sljt4wsXkhiVWfSHUmsjF1om32VrpVd5+OC29MJHU+CsriCssrP/J2L
yQIDAQAB
-----END PUBLIC KEY-----
'''

# SECURITY WARNING: keep the secret key used in production secret!
# base.py
SECRET_KEY = config('DJANGO_SECRET_KEY', default='django-insecure-your-secret-key')
#SECRET_KEY = config('SECRET_KEY')
# Application definition
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    
    # 第三方
    'rest_framework',
    'rest_framework_simplejwt',
    'rest_framework_simplejwt.token_blacklist',
    'channels',
    #'corsheaders',

    # 自定义应用
    'users',
    'friends',
    'groups',
    'chat_messages',
    'files',
    'ai',
    'ws',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    #'corsheaders.middleware.CorsMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'chat_backend.urls'

# settings/base.py 中正确的 TEMPLATES 配置
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],  # 可选：指定模板目录，根据你的项目调整
        'APP_DIRS': True,
        'OPTIONS': {  # ✅ 必须是字典，哪怕为空
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
            # 若有自定义模板库，加在这里；没有则保留空字典 {} 即可
            # 'libraries': {
            #     'custom_tags': 'your_app.templatetags.custom_tags',
            # },
        },
    },
]

WSGI_APPLICATION = 'chat_backend.wsgi.application'
ASGI_APPLICATION = 'chat_backend.asgi.application'  # 后续配置 Channels

# 数据库、缓存等将在具体环境配置中覆盖
DATABASES = {}
CACHES = {
    'default': {
        'BACKEND': 'django_redis.cache.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379/1',  # 第1个数据库
        'OPTIONS': {
            'CLIENT_CLASS': 'django_redis.client.DefaultClient',
            #'PASSWORD': '123456',
        }
    }
}

# 密码验证（保持默认）
AUTH_PASSWORD_VALIDATORS = []

# 国际化
LANGUAGE_CODE = 'zh-hans'
TIME_ZONE = 'Asia/Shanghai'
USE_I18N = True
USE_TZ = True

# 静态文件
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'static'
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# 自定义用户模型
AUTH_USER_MODEL = 'users.User'

# REST Framework 配置
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),
    'DEFAULT_PERMISSION_CLASSES': (
        'rest_framework.permissions.IsAuthenticated',
    ),
    'DEFAULT_RENDERER_CLASSES': (
        'rest_framework.renderers.JSONRenderer',
    ),
    'DEFAULT_PARSER_CLASSES': (
        'rest_framework.parsers.JSONParser',
    ),
    'EXCEPTION_HANDLER': 'chat_backend.utils.custom_exception_handler',
}

# JWT 配置
from datetime import timedelta

SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=15),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=7),
    'ROTATE_REFRESH_TOKENS': True,
    'BLACKLIST_AFTER_ROTATION': True,
}

# CORS
CORS_ALLOW_ALL_ORIGINS = False  # 开发时允许所有，生产环境需严格配置
CORS_ALLOW_CREDENTIALS = True
CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",  # 前端开发地址
    "http://127.0.0.1:3000",
    # 生产环境添加域名
]
# Channels 通道层（将在 development 中配置）
CHANNEL_LAYERS = {}

# 邮箱配置（开发用，生产环境建议使用环境变量）
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
RATELIMIT_ENABLE = True
RATELIMIT_USE_CACHE = 'default'

LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {process:d} {thread:d} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'verbose',
        },
        'file': {
            'class': 'logging.FileHandler',
            'filename': BASE_DIR / 'logs' / 'django.log',
            'formatter': 'verbose',
        },
    },
    'root': {
        'handlers': ['console', 'file'],
        'level': 'INFO',
    },
    'loggers': {
        'chat_messages': {
            'handlers': ['console', 'file'],
            'level': 'DEBUG',
            'propagate': False,
        },
        'files': {
            'handlers': ['console', 'file'],
            'level': 'DEBUG',
            'propagate': False,
        },
        'ws': {
            'handlers': ['console', 'file'],
            'level': 'DEBUG',
            'propagate': False,
        },
    },
}


# 媒体文件配置
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# 文件上传配置
FILE_UPLOAD_MAX_MEMORY_SIZE = 100 * 1024 * 1024  # 100MB
DATA_UPLOAD_MAX_MEMORY_SIZE = 100 * 1024 * 1024  # 100MB
FILE_UPLOAD_PERMISSIONS = 0o644
