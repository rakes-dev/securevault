from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.vault import Vault
from app.models.secret import Secret
from app.models.user import User
from app.schemas.secret import SecretCreate, SecretResponse
from app.routers.vaults import get_current_user

router = APIRouter()

def get_vault_or_404(vault_id: int, user: User, db: Session) -> Vault:
    vault = db.query(Vault).filter(Vault.id == vault_id, Vault.owner_id == user.id).first()
    if not vault:
        raise HTTPException(status_code=404, detail="Vault not found")
    return vault

@router.get("/{vault_id}/secrets", response_model=list[SecretResponse])
def list_secrets(vault_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    get_vault_or_404(vault_id, user, db)
    return db.query(Secret).filter(Secret.vault_id == vault_id).all()

@router.post("/{vault_id}/secrets", response_model=SecretResponse, status_code=status.HTTP_201_CREATED)
def create_secret(vault_id: int, body: SecretCreate, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    get_vault_or_404(vault_id, user, db)
    secret = Secret(key=body.key, ciphertext=body.ciphertext, vault_id=vault_id)
    db.add(secret)
    db.commit()
    db.refresh(secret)
    return secret

@router.delete("/{vault_id}/secrets/{secret_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_secret(vault_id: int, secret_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    get_vault_or_404(vault_id, user, db)
    secret = db.query(Secret).filter(Secret.id == secret_id, Secret.vault_id == vault_id).first()
    if not secret:
        raise HTTPException(status_code=404, detail="Secret not found")
    db.delete(secret)
    db.commit()
