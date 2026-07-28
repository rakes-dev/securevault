"""
Manages local config stored at ~/.vault/config.json
Holds: server URL, master key (never sent to server), session tokens.
"""
import json
import os
from pathlib import Path

CONFIG_DIR = Path.home() / ".vault"
CONFIG_FILE = CONFIG_DIR / "config.json"

def load() -> dict:
    if not CONFIG_FILE.exists():
        return {}
    with open(CONFIG_FILE) as f:
        return json.load(f)

def save(data: dict):
    CONFIG_DIR.mkdir(exist_ok=True)
    with open(CONFIG_FILE, "w") as f:
        json.dump(data, f, indent=2)
    os.chmod(CONFIG_FILE, 0o600)  # readable only by owner

def get(key: str, default: str = "") -> str:
    value = load().get(key, default)
    if value is None:
        return default
    return str(value)

def set_key(key: str, value):
    data = load()
    data[key] = value
    save(data)
