from django.test import SimpleTestCase
from django.conf import settings
from .utils import decrypt_rsa
import base64
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes, serialization

class EncryptionTest(SimpleTestCase):
    def test_rsa_decryption(self):
        """测试后端 RSA 解密逻辑是否与标准 OAEP 填充一致"""
        # 1. 准备公钥 (从 settings 加载)
        public_key = serialization.load_pem_public_key(
            settings.RSA_PUBLIC_KEY.encode('utf-8')
        )
        
        # 2. 模拟客户端加密测试数据
        test_message = "Secret Password 123"
        encrypted_data = public_key.encrypt(
            test_message.encode('utf-8'),
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )
        encrypted_b64 = base64.b64encode(encrypted_data).decode('utf-8')
        
        # 3. 调用后端 utils.decrypt_rsa 进行解密
        decrypted = decrypt_rsa(encrypted_b64)
        
        # 4. 验证解密结果
        self.assertEqual(decrypted, test_message)
