import typer
from vault import config, api
from vault.crypto import encrypt, decrypt

def _master_key() -> str:
    return config.get("master_key", "")

def _vault_id() -> int:
    raw = config.get("active_vault_id", "0")
    return int(raw)

def export_env():
    """Print all secrets as KEY=VALUE lines (suitable for > .env redirect)."""
    secrets = api.list_secrets(_vault_id())
    for s in secrets:
        value = decrypt(s["ciphertext"], _master_key())
        typer.echo(f'{s["key"]}={value}')

def push():
    """Push local .env file to the active vault (encrypts each value)."""
    typer.echo("Reading .env...")
    try:
        with open(".env") as f:
            lines = f.readlines()
    except FileNotFoundError:
        typer.echo("❌ No .env file found in current directory.", err=True)
        raise typer.Exit(1)
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        ciphertext = encrypt(value.strip(), _master_key())
        api.create_secret(_vault_id(), key.strip(), ciphertext)
        typer.echo(f"  ✅ {key.strip()} pushed")

def pull():
    """Pull all secrets from the active vault and write to .env."""
    secrets = api.list_secrets(_vault_id())
    with open(".env", "w") as f:
        for s in secrets:
            value = decrypt(s["ciphertext"], _master_key())
            f.write(f'{s["key"]}={value}\n')
    typer.echo(f"✅ {len(secrets)} secrets written to .env")
