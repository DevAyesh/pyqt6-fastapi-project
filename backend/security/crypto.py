from cryptography.fernet import Fernet
from backend.core.config import get_settings
import json
from typing import Dict, Any

settings = get_settings()

class CryptoManager:
    def __init__(self):
        # Ensure key is bytes
        key = settings.VOTE_ENCRYPTION_KEY
        if isinstance(key, str):
            key = key.encode()
        self.fernet = Fernet(key)

    def encrypt_data(self, data: Dict[str, Any]) -> str:
        """Encrypts a dictionary to a string token."""
        json_str = json.dumps(data)
        encrypted_bytes = self.fernet.encrypt(json_str.encode())
        return encrypted_bytes.decode()

    def decrypt_data(self, token: str) -> Dict[str, Any]:
        """Decrypts a string token back to a dictionary."""
        decrypted_bytes = self.fernet.decrypt(token.encode())
        return json.loads(decrypted_bytes.decode())

# Singleton instance
crypto_manager = CryptoManager()
