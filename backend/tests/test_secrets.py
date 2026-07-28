def _setup(client):
    client.post("/auth/register", json={"email": "s@example.com", "password": "pass"})
    res = client.post("/auth/login", json={"email": "s@example.com", "password": "pass"})
    headers = {"Authorization": f"Bearer {res.json()['access_token']}"}
    vault_id = client.post("/vaults", json={"name": "test-vault"}, headers=headers).json()["id"]
    return headers, vault_id

def test_create_and_list_secrets(client):
    headers, vault_id = _setup(client)
    client.post(f"/vaults/{vault_id}/secrets", json={"key": "DB_URL", "ciphertext": "ENCRYPTED_BLOB"}, headers=headers)
    res = client.get(f"/vaults/{vault_id}/secrets", headers=headers)
    assert res.status_code == 200
    secrets = res.json()
    assert len(secrets) == 1
    assert secrets[0]["key"] == "DB_URL"
    assert secrets[0]["ciphertext"] == "ENCRYPTED_BLOB"  # server returns ciphertext unchanged

def test_delete_secret(client):
    headers, vault_id = _setup(client)
    secret_id = client.post(f"/vaults/{vault_id}/secrets", json={"key": "API_KEY", "ciphertext": "BLOB"}, headers=headers).json()["id"]
    res = client.delete(f"/vaults/{vault_id}/secrets/{secret_id}", headers=headers)
    assert res.status_code == 204
