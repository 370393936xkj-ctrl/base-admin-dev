# app/utils/encryption.py
from cryptography.fernet import Fernet
import base64
import os


# 生产环境请务必在 .env 设置 ENCRYPTION_KEY
# 生成 Key 的命令: from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())
def get_cipher_suite():
    key = os.getenv("ENCRYPTION_KEY")
    if not key:
        # ⚠️ 警告：这是为了开发方便的默认 Key，生产环境必须换掉！
        # 这个 Key 必须是 32 url-safe base64-encoded bytes
        key = base64.urlsafe_b64encode(b"00000000000000000000000000000000")
    return Fernet(key)


def encrypt_value(value: str) -> str:
    """加密: 明文 -> 密文"""
    if not value:
        return ""
    try:
        cipher = get_cipher_suite()
        return cipher.encrypt(value.encode()).decode()
    except Exception as e:
        print(f"Encryption error: {e}")
        return value


def decrypt_value(token: str) -> str:
    """解密: 密文 -> 明文"""
    if not token:
        return ""
    try:
        cipher = get_cipher_suite()
        return cipher.decrypt(token.encode()).decode()
    except Exception:
        # 如果解密失败（比如 Key 变了，或者数据本来就没加密），为了防止崩坏，返回原值或空
        return ""
