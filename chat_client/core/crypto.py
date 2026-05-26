# core/crypto.py
import base64
import os
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.backends import default_backend
from cryptography.exceptions import InvalidTag
from PySide6.QtCore import QSettings

def encrypt_file_for_group(file_data: bytes, public_keys: dict):
    """
    为群聊加密文件：生成 AES 密钥，用每个成员的公钥加密密钥，返回加密数据、密钥字典、IV
    :param file_data: 原始文件数据（bytes）
    :param public_keys: 字典 {user_id: public_key_pem}
    :return: (encrypted_data_b64, encrypted_keys_dict, iv_b64)
    """
    aes_key = os.urandom(32)
    iv = os.urandom(12)
    aesgcm = AESGCM(aes_key)
    ciphertext = aesgcm.encrypt(iv, file_data, None)
    encrypted_data_b64 = base64.b64encode(ciphertext).decode('ascii')
    iv_b64 = base64.b64encode(iv).decode('ascii')

    encrypted_keys = {}
    for user_id, public_key_pem in public_keys.items():
        public_key = serialization.load_pem_public_key(public_key_pem.encode())
        encrypted_aes_key = public_key.encrypt(
            aes_key,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )
        encrypted_keys[str(user_id)] = base64.b64encode(encrypted_aes_key).decode('ascii')

    return encrypted_data_b64, encrypted_keys, iv_b64
def generate_rsa_keypair(key_size=2048):
    """
    生成RSA密钥对，返回 (private_pem, public_pem)
    private_pem: 未加密的PKCS#8格式私钥（PEM字符串）
    public_pem:   SubjectPublicKeyInfo格式公钥（PEM字符串）
    """
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=key_size,
        backend=default_backend()
    )
    public_key = private_key.public_key()

    # 序列化私钥（未加密）
    private_pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    ).decode('utf-8')

    # 序列化公钥
    public_pem = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    ).decode('utf-8')

    return private_pem, public_pem

def encrypt_private_key_with_password(private_key_pem, password):
    """
    使用用户密码加密私钥（用于安全存储）
    返回加密后的私钥（Base64字符串）
    这里使用PBKDF2派生密钥，AES-256-GCM加密
    """
    # 从密码派生密钥
    salt = os.urandom(16)
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
        backend=default_backend()
    )
    key = kdf.derive(password.encode('utf-8'))

    # 加密私钥
    aesgcm = AESGCM(key)
    iv = os.urandom(12)  # GCM推荐12字节IV
    ciphertext = aesgcm.encrypt(iv, private_key_pem.encode('utf-8'), None)

    # 组合 salt + iv + ciphertext，方便存储
    encrypted_data = salt + iv + ciphertext
    return base64.b64encode(encrypted_data).decode('ascii')

def decrypt_private_key_with_password(encrypted_data_b64, password):
    """
    使用密码解密加密的私钥
    返回原始私钥PEM字符串
    """
    encrypted_data = base64.b64decode(encrypted_data_b64)
    salt = encrypted_data[:16]
    iv = encrypted_data[16:28]
    ciphertext = encrypted_data[28:]

    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
        backend=default_backend()
    )
    key = kdf.derive(password.encode('utf-8'))

    aesgcm = AESGCM(key)
    plaintext = aesgcm.decrypt(iv, ciphertext, None)
    return plaintext.decode('utf-8')

'''
    def save_private_key_encrypted(user_id, private_key_pem, password):
    """
    将加密后的私钥保存到 QSettings（或文件）
    这里使用 QSettings，以 user_id 为键存储
    """
    encrypted = encrypt_private_key_with_password(private_key_pem, password)
    settings = QSettings("ChatSystem", "client")
    settings.setValue(f"private_key_{user_id}", encrypted)

def load_private_key_encrypted(user_id, password):
    """
    从 QSettings 加载并解密私钥
    """
    settings = QSettings("ChatSystem", "client")
    encrypted = settings.value(f"private_key_{user_id}", "")
    if not encrypted:
        return None
    return decrypt_private_key_with_password(encrypted, password)
'''
def encrypt_message(plain_text, recipient_public_key_pem):
    """
    使用接收方公钥加密消息
    返回: dict 包含 content_b64, encrypted_key_b64, iv_b64
    """
    # 加载接收方公钥
    public_key = serialization.load_pem_public_key(
        recipient_public_key_pem.encode('utf-8'),
        backend=default_backend()
    )
    # 生成随机AES-256密钥和12字节IV
    aes_key = os.urandom(32)  # 256位
    iv = os.urandom(12)       # GCM推荐12字节

    # 使用AES-GCM加密消息
    aesgcm = AESGCM(aes_key)
    ciphertext = aesgcm.encrypt(iv, plain_text.encode('utf-8'), None)

    # 用RSA公钥加密AES密钥
    encrypted_aes_key = public_key.encrypt(
        aes_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    return {
        'content': base64.b64encode(ciphertext).decode('ascii'),
        'encrypted_key': base64.b64encode(encrypted_aes_key).decode('ascii'),
        'iv': base64.b64encode(iv).decode('ascii')
    }


def decrypt_message(encrypted_content_b64, encrypted_key_b64, iv_b64, private_key_pem):
    """
    使用私钥解密消息
    返回: 明文字符串
    """
    # 加载私钥
    private_key = serialization.load_pem_private_key(
        private_key_pem.encode('utf-8'),
        password=None,
        backend=default_backend()
    )
    def pad_b64(s):
        return s + '=' * (-len(s) % 4)

    # Base64解码
    encrypted_content = base64.b64decode(pad_b64(encrypted_content_b64))
    encrypted_key = base64.b64decode(pad_b64(encrypted_key_b64))
    iv = base64.b64decode(pad_b64(iv_b64))

    # 用RSA私钥解密AES密钥
    aes_key = private_key.decrypt(
        encrypted_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    # 用AES密钥解密消息
    aesgcm = AESGCM(aes_key)
    try:
        plain_text = aesgcm.decrypt(iv, encrypted_content, None)
    except InvalidTag:
        raise ValueError("消息完整性验证失败，可能已被篡改")
    return plain_text.decode('utf-8')


def derive_public_key_pem_from_private_key(private_key_pem: str) -> str:
    private_key = serialization.load_pem_private_key(
        private_key_pem.encode('utf-8'),
        password=None,
        backend=default_backend()
    )
    public_key = private_key.public_key()
    return public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    ).decode('utf-8')


def encrypt_private_message(plain_text: str, recipient_public_key_pem: str, sender_private_key_pem: str,
                            sender_id: str, recipient_id: str) -> dict:
    recipient_public_key = serialization.load_pem_public_key(
        recipient_public_key_pem.encode('utf-8'),
        backend=default_backend()
    )
    sender_public_key_pem = derive_public_key_pem_from_private_key(sender_private_key_pem)
    sender_public_key = serialization.load_pem_public_key(
        sender_public_key_pem.encode('utf-8'),
        backend=default_backend()
    )

    aes_key = os.urandom(32)
    iv = os.urandom(12)
    aesgcm = AESGCM(aes_key)
    ciphertext = aesgcm.encrypt(iv, plain_text.encode('utf-8'), None)

    encrypted_key_for_recipient = recipient_public_key.encrypt(
        aes_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    encrypted_key_for_sender = sender_public_key.encrypt(
        aes_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    return {
        'content': base64.b64encode(ciphertext).decode('ascii'),
        'encrypted_key': base64.b64encode(encrypted_key_for_recipient).decode('ascii'),
        'encrypted_keys': {
            str(sender_id): base64.b64encode(encrypted_key_for_sender).decode('ascii'),
            str(recipient_id): base64.b64encode(encrypted_key_for_recipient).decode('ascii')
        },
        'iv': base64.b64encode(iv).decode('ascii')
    }


def encrypt_file(file_data, recipient_public_key_pem):
    """
    加密文件数据
    file_data: bytes
    返回: (encrypted_data_b64, encrypted_key_b64, iv_b64)
    """
    # 加载接收方公钥
    public_key = serialization.load_pem_public_key(
        recipient_public_key_pem.encode('utf-8'),
        backend=default_backend()
    )
    # 生成随机AES-256密钥和IV
    aes_key = os.urandom(32)
    iv = os.urandom(12)

    # AES-GCM加密文件数据
    aesgcm = AESGCM(aes_key)
    encrypted_data = aesgcm.encrypt(iv, file_data, None)

    # 加密AES密钥
    encrypted_key = public_key.encrypt(
        aes_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    return (
        base64.b64encode(encrypted_data).decode('ascii'),
        base64.b64encode(encrypted_key).decode('ascii'),
        base64.b64encode(iv).decode('ascii')
    )


def decrypt_file(encrypted_data: bytes, encrypted_key_b64: str, iv_b64: str, private_key_pem: str) -> bytes:
    """
    使用私钥解密文件数据
    :param encrypted_data: 加密的文件数据（已解码的字节）
    :param encrypted_key_b64: 加密的 AES 密钥（base64 字符串）
    :param iv_b64: 初始化向量（base64 字符串）
    :param private_key_pem: RSA 私钥（PEM 格式字符串）
    :return: 解密后的原始文件数据（bytes）
    """
    from cryptography.hazmat.primitives.asymmetric import padding
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    from cryptography.hazmat.backends import default_backend
    import base64

    private_key = serialization.load_pem_private_key(
        private_key_pem.encode('utf-8'),
        password=None,
        backend=default_backend()
    )
    def pad_b64(s):
        return s + '=' * (-len(s) % 4)

    encrypted_key = base64.b64decode(pad_b64(encrypted_key_b64))
    iv = base64.b64decode(pad_b64(iv_b64))

    # 解密 AES 密钥
    aes_key = private_key.decrypt(
        encrypted_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    # 用 AES 密钥解密文件数据
    aesgcm = AESGCM(aes_key)
    try:
        plain_data = aesgcm.decrypt(iv, encrypted_data, None)
    except Exception as e:
        raise ValueError(f"文件完整性验证失败: {e}")
    return plain_data


# core/crypto.py
def encrypt_group_message(plain_text, group_members_public_keys):
    """
    加密群消息
    :param plain_text: 消息明文
    :param group_members_public_keys: 字典 {user_id: public_key_pem}
    :return: (encrypted_content, encrypted_keys_dict, iv)
    """
    # 生成随机 AES 密钥和 IV
    aes_key = os.urandom(32)
    iv = os.urandom(12)
    # 加密消息
    aesgcm = AESGCM(aes_key)
    ciphertext = aesgcm.encrypt(iv, plain_text.encode('utf-8'), None)
    encrypted_content = base64.b64encode(ciphertext).decode('ascii')
    iv_b64 = base64.b64encode(iv).decode('ascii')

    # 为每个成员加密 AES 密钥
    encrypted_keys = {}
    for user_id, public_key_pem in group_members_public_keys.items():
        public_key = serialization.load_pem_public_key(public_key_pem.encode())
        encrypted_aes_key = public_key.encrypt(
            aes_key,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )
        encrypted_keys[user_id] = base64.b64encode(encrypted_aes_key).decode('ascii')

    return encrypted_content, encrypted_keys, iv_b64

def decrypt_group_message(encrypted_content_b64, iv_b64, encrypted_key_b64, private_key_pem):
    """群聊解密：用私钥解密 AES 密钥，再解密内容"""
    private_key = serialization.load_pem_private_key(
        private_key_pem.encode('utf-8'),
        password=None,
        backend=default_backend()
    )
    def pad_b64(s):
        return s + '=' * (-len(s) % 4)

    encrypted_key = base64.b64decode(pad_b64(encrypted_key_b64))
    aes_key = private_key.decrypt(
        encrypted_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    encrypted_content = base64.b64decode(pad_b64(encrypted_content_b64))
    nonce = base64.b64decode(pad_b64(iv_b64))
    aesgcm = AESGCM(aes_key)
    plain_text = aesgcm.decrypt(nonce, encrypted_content, None)
    return plain_text.decode('utf-8')

# 以下为私钥存储辅助函数（简化版，实际应加密存储）
import json
import hashlib
from Crypto.Cipher import AES  # 需安装 pycryptodome
from Crypto.Util.Padding import pad, unpad

def derive_key_from_password(password: str, salt: bytes = None) -> (bytes, bytes):
    """从密码派生32字节AES密钥"""
    if salt is None:
        salt = os.urandom(16)
    key = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000, dklen=32)
    return key, salt

def encrypt_private_key(private_key_pem: str, password: str) -> str:
    """用密码加密私钥，返回JSON字符串（包含salt和密文）"""
    key, salt = derive_key_from_password(password)
    cipher = AES.new(key, AES.MODE_CBC)
    ct_bytes = cipher.encrypt(pad(private_key_pem.encode('utf-8'), AES.block_size))
    iv = cipher.iv
    # 返回包含salt, iv, 密文的字典，base64编码
    result = {
        'salt': base64.b64encode(salt).decode('ascii'),
        'iv': base64.b64encode(iv).decode('ascii'),
        'ciphertext': base64.b64encode(ct_bytes).decode('ascii')
    }
    return json.dumps(result)

def decrypt_private_key(encrypted_data: str, password: str) -> str:
    """用密码解密私钥，返回私钥PEM字符串"""
    data = json.loads(encrypted_data)
    salt = base64.b64decode(data['salt'])
    iv = base64.b64decode(data['iv'])
    ciphertext = base64.b64decode(data['ciphertext'])
    key, _ = derive_key_from_password(password, salt)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    plain_padded = cipher.decrypt(ciphertext)
    plain = unpad(plain_padded, AES.block_size)
    return plain.decode('utf-8')

# ================== 登录密码加密 ==================
def encrypt_password(password, server_public_key_pem):
    """
    使用服务器公钥（RSA）加密登录密码
    返回 Base64 编码的密文
    """
    public_key = serialization.load_pem_public_key(
        server_public_key_pem.encode('utf-8'),
        backend=default_backend()
    )
    encrypted = public_key.encrypt(
        password.encode('utf-8'),
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    return base64.b64encode(encrypted).decode('ascii')
