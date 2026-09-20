def test_register_creates_user(client):
    payload = {"username": "registered", "email": "registered@example.com", "password": "supersecret"}
    response = client.post("/auth/register", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == "registered"
    assert "password" not in data
    assert "hashed_password" not in data


def test_register_duplicate_username_returns_400(client, user):
    payload = {"username": user["username"], "email": "someoneelse@example.com", "password": "supersecret"}
    response = client.post("/auth/register", json=payload)
    assert response.status_code == 400


def test_login_with_correct_credentials_returns_token(client):
    client.post(
        "/auth/register",
        json={"username": "loginuser", "email": "loginuser@example.com", "password": "supersecret"},
    )
    response = client.post("/auth/login", json={"username": "loginuser", "password": "supersecret"})
    assert response.status_code == 200
    data = response.json()
    assert data["token_type"] == "bearer"
    assert isinstance(data["access_token"], str) and len(data["access_token"]) > 0


def test_login_with_wrong_password_returns_401(client):
    client.post(
        "/auth/register",
        json={"username": "loginuser2", "email": "loginuser2@example.com", "password": "supersecret"},
    )
    response = client.post("/auth/login", json={"username": "loginuser2", "password": "wrongpassword"})
    assert response.status_code == 401


def test_login_with_nonexistent_username_returns_401(client):
    response = client.post("/auth/login", json={"username": "ghost", "password": "whatever"})
    assert response.status_code == 401