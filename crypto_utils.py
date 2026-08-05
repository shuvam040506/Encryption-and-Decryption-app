"""
Encryption and Decryption Utility Module
Handles encryption/decryption of text messages and images
"""

import base64
import os
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


class CryptoManager:
    """Manages encryption and decryption operations"""
    
    def __init__(self):
        self.key = None
        self.cipher = None
    
    def generate_key_from_password(self, password: str, salt: bytes = None) -> tuple:
        """
        Generate encryption key from password
        Returns: (key, salt)
        """
        if salt is None:
            salt = os.urandom(16)
        
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=100000,
        )
        key = base64.urlsafe_b64encode(kdf.derive(password.encode()))
        return key, salt
    
    def set_key(self, key: bytes):
        """Set the encryption key and initialize cipher"""
        self.key = key
        self.cipher = Fernet(key)
    
    def encrypt_text(self, text: str) -> bytes:
        """Encrypt text message"""
        if not self.cipher:
            raise ValueError("Key not set. Please set encryption key first.")
        
        return self.cipher.encrypt(text.encode())
    
    def decrypt_text(self, encrypted_data: bytes) -> str:
        """Decrypt text message"""
        if not self.cipher:
            raise ValueError("Key not set. Please set encryption key first.")
        
        return self.cipher.decrypt(encrypted_data).decode()
    
    def encrypt_image(self, image_path: str) -> bytes:
        """Encrypt image file"""
        if not self.cipher:
            raise ValueError("Key not set. Please set encryption key first.")
        
        with open(image_path, 'rb') as file:
            image_data = file.read()
        
        return self.cipher.encrypt(image_data)
    
    def decrypt_image(self, encrypted_data: bytes) -> bytes:
        """Decrypt image data"""
        if not self.cipher:
            raise ValueError("Key not set. Please set encryption key first.")
        
        return self.cipher.decrypt(encrypted_data)
    
    def save_encrypted_data(self, encrypted_data: bytes, output_path: str, salt: bytes):
        """Save encrypted data to file with salt"""
        with open(output_path, 'wb') as file:
            # Write salt first (16 bytes), then encrypted data
            file.write(salt)
            file.write(encrypted_data)
    
    def load_encrypted_data(self, input_path: str) -> tuple:
        """Load encrypted data from file
        Returns: (encrypted_data, salt)
        """
        with open(input_path, 'rb') as file:
            salt = file.read(16)  # First 16 bytes are salt
            encrypted_data = file.read()  # Rest is encrypted data
        
        return encrypted_data, salt
    
    def text_to_base64(self, text: str) -> str:
        """Convert text to base64 string"""
        return base64.b64encode(text.encode()).decode()
    
    def base64_to_text(self, base64_str: str) -> str:
        """Convert base64 string back to text"""
        return base64.b64decode(base64_str.encode()).decode()


def encrypt_message_to_text(message: str, password: str) -> str:
    """
    Encrypt a message and return as base64 text
    Format: salt(base64) + '.' + encrypted_data(base64)
    """
    crypto = CryptoManager()
    key, salt = crypto.generate_key_from_password(password)
    crypto.set_key(key)
    
    encrypted = crypto.encrypt_text(message)
    
    # Combine salt and encrypted data as base64 strings
    salt_b64 = base64.b64encode(salt).decode()
    encrypted_b64 = base64.b64encode(encrypted).decode()
    
    return f"{salt_b64}.{encrypted_b64}"


def decrypt_message_from_text(encrypted_text: str, password: str) -> str:
    """
    Decrypt a message from base64 text format
    """
    try:
        # Split salt and encrypted data
        salt_b64, encrypted_b64 = encrypted_text.split('.')
        salt = base64.b64decode(salt_b64.encode())
        encrypted_data = base64.b64decode(encrypted_b64.encode())
        
        crypto = CryptoManager()
        key, _ = crypto.generate_key_from_password(password, salt)
        crypto.set_key(key)
        
        return crypto.decrypt_text(encrypted_data)
    except Exception as e:
        raise ValueError(f"Decryption failed: {str(e)}")


def encrypt_image_to_file(image_path: str, output_path: str, password: str):
    """Encrypt an image file and save to output path"""
    crypto = CryptoManager()
    key, salt = crypto.generate_key_from_password(password)
    crypto.set_key(key)
    
    encrypted_data = crypto.encrypt_image(image_path)
    crypto.save_encrypted_data(encrypted_data, output_path, salt)


def decrypt_image_from_file(encrypted_path: str, output_path: str, password: str):
    """Decrypt an encrypted image file and save to output path"""
    crypto = CryptoManager()
    
    encrypted_data, salt = crypto.load_encrypted_data(encrypted_path)
    key, _ = crypto.generate_key_from_password(password, salt)
    crypto.set_key(key)
    
    decrypted_data = crypto.decrypt_image(encrypted_data)
    
    with open(output_path, 'wb') as file:
        file.write(decrypted_data)
