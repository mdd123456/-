# users/utils.py
import random
import base64
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes
from django.conf import settings

def generate_verification_code(length=6):
    """生成6位数字验证码"""
    return ''.join([str(random.randint(0, 9)) for _ in range(length)])

def decrypt_rsa(encrypted_base64):
    """
    使用配置的私钥解密 Base64 编码的密文，返回明文字符串
    """


    private_key = serialization.load_pem_private_key(
        settings.RSA_PRIVATE_KEY.encode('utf-8'),
        password=None
    )
    encrypted_data = base64.b64decode(encrypted_base64)
    plaintext = private_key.decrypt(
        encrypted_data,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    return plaintext.decode('utf-8')