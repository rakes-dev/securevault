def test_register_success(client):
    res = client.post("/auth/register", json={"email": "test@example.com", "password": "secret123"})
    assert res.status_code == 201
    data = res.json()
    assert "access_token" in data
    assert "refresh_token" in data

def test_register_duplicate_email(client):
    client.post("/auth/register", json={"email": "dup@example.com", "password": "pass"})
    res = client.post("/auth/register", json={"email": "dup@example.com", "password": "pass"})
    assert res.status_code == 400

def test_login_success(client):
    client.post("/auth/register", json={"email": "login@example.com", "password": "mypass"})
    res = client.post("/auth/login", json={"email": "login@example.com", "password": "mypass"})
    assert res.status_code == 200
    assert "access_token" in res.json()

def test_login_wrong_password(client):
    client.post("/auth/register", json={"email": "bad@example.com", "password": "correct"})
    res = client.post("/auth/login", json={"email": "bad@example.com", "password": "wrong"})
    assert res.status_code == 401
