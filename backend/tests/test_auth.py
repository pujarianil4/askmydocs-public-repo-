def test_register_returns_token(client):
    res = client.post("/api/auth/register", json={"email": "a@b.com", "password": "password123"})
    assert res.status_code == 200
    data = res.json()
    assert "access_token" in data
    assert data["user"]["email"] == "a@b.com"
    assert "share_token" in data["user"]


def test_register_duplicate_returns_400(client):
    client.post("/api/auth/register", json={"email": "dup@b.com", "password": "password123"})
    res = client.post("/api/auth/register", json={"email": "dup@b.com", "password": "password123"})
    assert res.status_code == 400


def test_login_correct_credentials(client):
    client.post("/api/auth/register", json={"email": "x@b.com", "password": "password123"})
    res = client.post("/api/auth/login", json={"email": "x@b.com", "password": "password123"})
    assert res.status_code == 200
    assert "access_token" in res.json()


def test_login_wrong_password_returns_401(client):
    client.post("/api/auth/register", json={"email": "y@b.com", "password": "password123"})
    res = client.post("/api/auth/login", json={"email": "y@b.com", "password": "wrongpass"})
    assert res.status_code == 401


def test_me_returns_user(client):
    reg = client.post("/api/auth/register", json={"email": "me@b.com", "password": "password123"})
    token = reg.json()["access_token"]
    res = client.get("/api/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert res.status_code == 200
    assert res.json()["email"] == "me@b.com"


def test_me_without_token_returns_403(client):
    res = client.get("/api/auth/me")
    assert res.status_code in (401, 403)
