def test_create_user(client):
    payload = {
        "username": "newcashier",
        "email": "newcashier@example.com",
        "password": "supersecret",
        "role": "cashier",
    }
    response = client.post("/users/", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == "newcashier"
    assert "password" not in data
    assert "hashed_password" not in data


def test_create_user_short_password_returns_422(client):
    payload = {"username": "shortpass", "email": "shortpass@example.com", "password": "123"}
    response = client.post("/users/", json=payload)
    assert response.status_code == 422


def test_create_user_invalid_role_returns_422(client):
    payload = {
        "username": "badrole",
        "email": "badrole@example.com",
        "password": "supersecret",
        "role": "superadmin",
    }
    response = client.post("/users/", json=payload)
    assert response.status_code == 422


def test_create_user_invalid_email_returns_422(client):
    payload = {"username": "bademail", "email": "not-an-email", "password": "supersecret"}
    response = client.post("/users/", json=payload)
    assert response.status_code == 422


def test_create_user_duplicate_username_returns_400(client, user):
    payload = {"username": user["username"], "email": "different@example.com", "password": "supersecret"}
    response = client.post("/users/", json=payload)
    assert response.status_code == 400


def test_create_user_duplicate_email_returns_400(client, user):
    payload = {"username": "differentuser", "email": user["email"], "password": "supersecret"}
    response = client.post("/users/", json=payload)
    assert response.status_code == 400


def test_list_users(client, user):
    response = client.get("/users/")
    assert response.status_code == 200
    ids = [item["id"] for item in response.json()]
    assert user["id"] in ids


def test_get_user(client, user):
    response = client.get(f"/users/{user['id']}")
    assert response.status_code == 200


def test_get_nonexistent_user_returns_404(client):
    response = client.get("/users/999999")
    assert response.status_code == 404


def test_update_user(client, user):
    response = client.put(f"/users/{user['id']}", json={"full_name": "Updated Name"})
    assert response.status_code == 200
    assert response.json()["full_name"] == "Updated Name"


def test_delete_user(client, user):
    response = client.delete(f"/users/{user['id']}")
    assert response.status_code == 204
    response = client.get(f"/users/{user['id']}")
    assert response.status_code == 404