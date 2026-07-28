from pydantic import BaseModel
from datetime import datetime

class VaultCreate(BaseModel):
    name: str

class VaultResponse(BaseModel):
    id: int
    name: str
    owner_id: int
    created_at: datetime

    class Config:
        from_attributes = True
