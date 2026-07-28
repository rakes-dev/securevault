from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import decode_token
from app.models.user import User
from app.models.vault import Vault
from app.schemas.vault import VaultCreate, VaultResponse
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import Annotated

router = APIRouter()
bearer = HTTPBearer()

def get_current_user(credentials: Annotated[HTTPAuthorizationCredentials, Depends(bearer)], db: Session = Depends(get_db)) -> User:
    try:
        payload = decode_token(credentials.credentials)
        user = db.query(User).filter(User.id == int(payload["sub"])).first()
        if not user:
            raise HTTPException(status_code=401, detail="User not found")
        return user
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")

@router.get("", response_model=list[VaultResponse])
def list_vaults(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(Vault).filter(Vault.owner_id == user.id).all()

@router.post("", response_model=VaultResponse, status_code=status.HTTP_201_CREATED)
def create_vault(body: VaultCreate, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    vault = Vault(name=body.name, owner_id=user.id)
    db.add(vault)
    db.commit()
    db.refresh(vault)
    return vault

@router.delete("/{vault_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_vault(vault_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    vault = db.query(Vault).filter(Vault.id == vault_id, Vault.owner_id == user.id).first()
    if not vault:
        raise HTTPException(status_code=404, detail="Vault not found")
    db.delete(vault)
    db.commit()
