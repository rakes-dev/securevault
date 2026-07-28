"""
Client-side encryption using Fernet (AES-128-CBC + HMAC-SHA256).
The master key never leaves this machine.
"""
import os
import base64
from cryptography.fernet import Fernet

def generate_master_key() -> str:
    """Generate a new Fernet key and return as a URL-safe base64 string."""
    return Fernet.generate_key().decode()

def encrypt(plaintext: str, master_key: str) -> str:
    """Encrypt a plaintext string. Returns base64-encoded ciphertext."""
    f = Fernet(master_key.encode())
    return f.encrypt(plaintext.encode()).decode()

def decrypt(ciphertext: str, master_key: str) -> str:
    """Decrypt a ciphertext string. Returns original plaintext."""
    f = Fernet(master_key.encode())
    return f.decrypt(ciphertext.encode()).decode()
