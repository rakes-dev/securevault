"""
HTTP client for communicating with the SecureVault FastAPI backend.
All secrets are already encrypted before being passed to these functions.
"""
import httpx
from vault.config import get

def _client() -> httpx.Client:
    base_url = get("server_url", "http://localhost:8000")
    token = get("access_token", "")
    return httpx.Client(base_url=base_url, headers={"Authorization": f"Bearer {token}"})

def register(email: str, password: str) -> dict:
    with httpx.Client(base_url=get("server_url", "http://localhost:8000")) as c:
        res = c.post("/auth/register", json={"email": email, "password": password})
        res.raise_for_status()
        return res.json()

def login(email: str, password: str) -> dict:
    with httpx.Client(base_url=get("server_url", "http://localhost:8000")) as c:
        res = c.post("/auth/login", json={"email": email, "password": password})
        res.raise_for_status()
        return res.json()

def list_vaults() -> list:
    with _client() as c:
        return c.get("/vaults").raise_for_status().json()

def create_vault(name: str) -> dict:
    with _client() as c:
        return c.post("/vaults", json={"name": name}).raise_for_status().json()

def delete_vault(vault_id: int):
    with _client() as c:
        c.delete(f"/vaults/{vault_id}").raise_for_status()

def list_secrets(vault_id: int) -> list:
    with _client() as c:
        return c.get(f"/vaults/{vault_id}/secrets").raise_for_status().json()

def create_secret(vault_id: int, key: str, ciphertext: str) -> dict:
    with _client() as c:
        return c.post(f"/vaults/{vault_id}/secrets", json={"key": key, "ciphertext": ciphertext}).raise_for_status().json()

def delete_secret(vault_id: int, secret_id: int):
    with _client() as c:
        c.delete(f"/vaults/{vault_id}/secrets/{secret_id}").raise_for_status()
