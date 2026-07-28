from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.database import Base, engine
from app.models.user import User
from app.models.vault import Vault
from app.models.secret import Secret

app = FastAPI(title="SecureVault API", description="Zero-knowledge secrets manager", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.origins,  # type: ignore[arg-type]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from app.routers import auth, vaults, secrets
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(vaults.router, prefix="/vaults", tags=["vaults"])
app.include_router(secrets.router, prefix="/vaults", tags=["secrets"])

Base.metadata.create_all(bind=engine)

@app.get("/health")
def health():
    return {"status": "ok"}
