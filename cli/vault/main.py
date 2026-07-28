import typer
from vault import config, api
from vault.crypto import generate_master_key
from vault.commands import auth, secrets, sync

app = typer.Typer(
    name="vault",
    help="SecureVault CLI — zero-knowledge secrets manager",
    add_completion=False,
)


@app.command()
def register(
    email: str = typer.Option(..., prompt=True),
    password: str = typer.Option(..., prompt=True, hide_input=True, confirmation_prompt=True),
):
    """Create a new account."""
    try:
        tokens = api.register(email, password)
        config.set_key("access_token", tokens["access_token"])
        config.set_key("refresh_token", tokens["refresh_token"])
        typer.echo("✅ Account created and logged in.")
    except Exception as e:
        typer.echo(f"❌ Registration failed: {e}", err=True)
        raise typer.Exit(1)


@app.command()
def init():
    """Generate a local master key for client-side encryption."""
    key = generate_master_key()
    config.set_key("master_key", key)
    typer.echo("✅ Master key generated and stored locally.")


@app.command()
def create(name: str = typer.Argument(..., help="Name of the vault")):
    """Create a new vault."""
    try:
        vault = api.create_vault(name)
        config.set_key("active_vault_id", str(vault["id"]))
        typer.echo(f"✅ Vault '{name}' created and set as active.")
    except Exception as e:
        typer.echo(f"❌ Failed to create vault: {e}", err=True)
        raise typer.Exit(1)


@app.command("list")
def list_vaults():
    """List all vaults."""
    try:
        vaults = api.list_vaults()
        if not vaults:
            typer.echo("No vaults found. Create one with: vault create <name>")
            return
        for v in vaults:
            active = " ← active" if str(v["id"]) == config.get("active_vault_id") else ""
            typer.echo(f"  [{v['id']}] {v['name']}{active}")
    except Exception as e:
        typer.echo(f"❌ Failed to list vaults: {e}", err=True)
        raise typer.Exit(1)


@app.command()
def use(vault_id: int = typer.Argument(..., help="Vault ID to activate")):
    """Set the active vault."""
    config.set_key("active_vault_id", str(vault_id))
    typer.echo(f"✅ Active vault set to ID {vault_id}.")


app.command("login")(auth.login)
app.command("logout")(auth.logout)
app.add_typer(auth.app, name="auth")
app.command("set")(secrets.set_secret)
app.command("get")(secrets.get_secret)
app.command("delete")(secrets.delete_secret)
app.command("export")(sync.export_env)
app.command("push")(sync.push)
app.command("pull")(sync.pull)

if __name__ == "__main__":
    app()