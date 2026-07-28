def _auth_headers(client):
    client.post("/auth/register", json={"email": "v@example.com", "password": "pass123"})
    res = client.post("/auth/login", json={"email": "v@example.com", "password": "pass123"})
    token = res.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

def test_create_vault(client):
    headers = _auth_headers(client)
    res = client.post("/vaults", json={"name": "my-project"}, headers=headers)
    assert res.status_code == 201
    assert res.json()["name"] == "my-project"

def test_list_vaults(client):
    headers = _auth_headers(client)
    client.post("/vaults", json={"name": "vault-a"}, headers=headers)
    client.post("/vaults", json={"name": "vault-b"}, headers=headers)
    res = client.get("/vaults", headers=headers)
    assert res.status_code == 200
    assert len(res.json()) == 2

def test_delete_vault(client):
    headers = _auth_headers(client)
    vault_id = client.post("/vaults", json={"name": "to-delete"}, headers=headers).json()["id"]
    res = client.delete(f"/vaults/{vault_id}", headers=headers)
    assert res.status_code == 204
