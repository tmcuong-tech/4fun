#!/usr/bin/env python3
"""
Cryptography Utilities
Mã hóa và bảo mật giao tiếp
"""

import base64
import hashlib
import hmac
import json
import secrets
from typing import Dict, Any, Optional, Tuple
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

class CryptoUtils:
    """Utilities for encryption and decryption"""
    
    def __init__(self, key: bytes = None):
        if key is None:
            key = b"your_32_byte_encryption_key_here_1234"
        self.key = key[:32]  # AES-256
    
    def encrypt(self, data: Any) -> Tuple[bytes, bytes]:
        """
        Encrypt data with AES-256-CBC
        Returns: (encrypted_data, iv)
        """
        if isinstance(data, dict):
            data = json.dumps(data)
        elif not isinstance(data, bytes):
            data = str(data).encode()
        
        iv = secrets.token_bytes(16)
        cipher = AES.new(self.key, AES.MODE_CBC, iv)
        
        padded_data = pad(data, AES.block_size)
        encrypted = cipher.encrypt(padded_data)
        
        return encrypted, iv
    
    def decrypt(self, encrypted_data: bytes, iv: bytes) -> Any:
        """Decrypt data with AES-256-CBC"""
        cipher = AES.new(self.key, AES.MODE_CBC, iv)
        decrypted = cipher.decrypt(encrypted_data)
        unpadded = unpad(decrypted, AES.block_size)
        
        try:
            return json.loads(unpadded.decode())
        except:
            return unpadded.decode()
    
    def encrypt_message(self, data: Dict) -> str:
        """Encrypt message and return base64 encoded"""
        encrypted, iv = self.encrypt(data)
        combined = iv + encrypted
        return base64.b64encode(combined).decode()
    
    def decrypt_message(self, encoded: str) -> Dict:
        """Decrypt base64 encoded message"""
        combined = base64.b64decode(encoded)
        iv = combined[:16]
        encrypted = combined[16:]
        return self.decrypt(encrypted, iv)
    
    def generate_hmac(self, data: str) -> str:
        """Generate HMAC for data"""
        return hmac.new(self.key, data.encode(), hashlib.sha256).hexdigest()
    
    def verify_hmac(self, data: str, signature: str) -> bool:
        """Verify HMAC signature"""
        expected = self.generate_hmac(data)
        return hmac.compare_digest(expected, signature)
    
    def generate_id(self) -> str:
        """Generate unique ID"""
        return secrets.token_hex(16)
    
    @staticmethod
    def hash_password(password: str) -> str:
        """Hash password with salt"""
        salt = secrets.token_hex(16)
        return hashlib.sha256((salt + password).encode()).hexdigest() + ":" + salt
    
    @staticmethod
    def verify_password(password: str, hashed: str) -> bool:
        """Verify password"""
        try:
            hash_part, salt = hashed.split(":")
            return hash_part == hashlib.sha256((salt + password).encode()).hexdigest()
        except:
            return False

# ============================================================
# Example usage
# ============================================================
if __name__ == "__main__":
    crypto = CryptoUtils()
    
    # Test encryption
    data = {"command": "ping", "bot_id": "test123"}
    
    encrypted = crypto.encrypt_message(data)
    print(f"Encrypted: {encrypted}")
    
    decrypted = crypto.decrypt_message(encrypted)
    print(f"Decrypted: {decrypted}")