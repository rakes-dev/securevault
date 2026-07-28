import typer
from vault import config, api

app = typer.Typer()

@app.command()
def login(
    email: str = typer.Option(..., prompt=True),
    password: str = typer.Option(..., prompt=True, hide_input=True),
):
    """Log in and store session tokens locally."""
    try:
        tokens = api.login(email, password)
        config.set_key("access_token", tokens["access_token"])
        config.set_key("refresh_token", tokens["refresh_token"])
        typer.echo("✅ Logged in successfully.")
    except Exception as e:
        typer.echo(f"❌ Login failed: {e}", err=True)
        raise typer.Exit(1)

@app.command()
def logout():
    """Clear local session tokens."""
    config.save({k: v for k, v in config.load().items() if k not in ("access_token", "refresh_token")})
    typer.echo("Logged out.")
