import unittest
from .crypto import (
    generate_rsa_keypair, encrypt_message, decrypt_message,
    encrypt_file, decrypt_file
)
import base64

class TestClientCrypto(unittest.TestCase):
    def setUp(self):
        # 每次测试生成新的密钥对
        self.priv, self.pub = generate_rsa_keypair()

    def test_message_encryption_decryption(self):
        """测试消息的 RSA-OAEP + AES-GCM 端到端加密解密"""
        original_text = "Hello, this is a secret message! 🔒"
        
        # 1. 加密
        encrypted_result = encrypt_message(original_text, self.pub)
        
        # 2. 解密
        decrypted_text = decrypt_message(
            encrypted_result['content'],
            encrypted_result['encrypted_key'],
            encrypted_result['iv'],
            self.priv
        )
        
        self.assertEqual(original_text, decrypted_text)

    def test_file_encryption_decryption(self):
        """测试文件的端到端加密解密"""
        original_data = b"This is some binary file content \x00\x01\x02"
        
        # 1. 加密
        enc_data_b64, enc_key_b64, iv_b64 = encrypt_file(original_data, self.pub)
        
        # 2. 解密
        enc_data = base64.b64decode(enc_data_b64)
        decrypted_data = decrypt_file(
            enc_data,
            enc_key_b64,
            iv_b64,
            self.priv
        )
        
        self.assertEqual(original_data, decrypted_data)

if __name__ == '__main__':
    unittest.main()
