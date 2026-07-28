import typer
from vault import config, api
from vault.crypto import encrypt, decrypt

def _master_key() -> str:
    key = config.get("master_key")
    if not key:
        typer.echo("❌ No master key found. Run: vault auth init", err=True)
        raise typer.Exit(1)
    return key

def _vault_id() -> int:
    vid = config.get("active_vault_id")
    if not vid:
        typer.echo("❌ No active vault. Run: vault list then vault use <id>", err=True)
        raise typer.Exit(1)
    return int(vid)

def set_secret(key: str, value: str):
    """Encrypt VALUE locally and store under KEY in the active vault."""
    ciphertext = encrypt(value, _master_key())
    api.create_secret(_vault_id(), key, ciphertext)
    typer.echo(f"✅ {key} stored (encrypted).")

def get_secret(key: str):
    """Fetch and decrypt a secret by KEY from the active vault."""
    secrets = api.list_secrets(_vault_id())
    match = next((s for s in secrets if s["key"] == key), None)
    if not match:
        typer.echo(f"❌ Key '{key}' not found.", err=True)
        raise typer.Exit(1)
    typer.echo(decrypt(match["ciphertext"], _master_key()))

def list_secrets():
    """List all secret keys in the active vault (values not shown)."""
    secrets = api.list_secrets(_vault_id())
    if not secrets:
        typer.echo("No secrets found.")
        return
    for s in secrets:
        typer.echo(f"  {s['key']}")

def delete_secret(key: str):
    """Delete a secret by KEY from the active vault."""
    secrets = api.list_secrets(_vault_id())
    match = next((s for s in secrets if s["key"] == key), None)
    if not match:
        typer.echo(f"❌ Key '{key}' not found.", err=True)
        raise typer.Exit(1)
    api.delete_secret(_vault_id(), match["id"])
    typer.echo(f"🗑️  {key} deleted.")
