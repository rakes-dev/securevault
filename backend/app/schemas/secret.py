from pydantic import BaseModel
from datetime import datetime

class SecretCreate(BaseModel):
    key: str
    ciphertext: str  # client sends already-encrypted value

class SecretResponse(BaseModel):
    id: int
    key: str
    ciphertext: str  # server returns ciphertext; client decrypts locally
    vault_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
