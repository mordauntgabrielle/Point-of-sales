def test_create_customer(client):
    response = client.post("/customers/", json={"name": "John Smith", "email": "john.smith@example.com"})
    assert response.status_code == 201
    assert response.json()["name"] == "John Smith"


def test_create_customer_missing_name_returns_422(client):
    response = client.post("/customers/", json={"email": "no.name@example.com"})
    assert response.status_code == 422


def test_create_customer_invalid_email_returns_422(client):
    response = client.post("/customers/", json={"name": "Bad Email", "email": "not-an-email"})
    assert response.status_code == 422


def test_create_customer_duplicate_email_returns_400(client, customer):
    response = client.post("/customers/", json={"name": "Someone Else", "email": customer["email"]})
    assert response.status_code == 400


def test_list_customers(client, customer):
    response = client.get("/customers/")
    assert response.status_code == 200
    ids = [item["id"] for item in response.json()]
    assert customer["id"] in ids


def test_get_customer(client, customer):
    response = client.get(f"/customers/{customer['id']}")
    assert response.status_code == 200


def test_get_nonexistent_customer_returns_404(client):
    response = client.get("/customers/999999")
    assert response.status_code == 404


def test_update_customer(client, customer):
    response = client.put(f"/customers/{customer['id']}", json={"phone": "555-9999"})
    assert response.status_code == 200
    assert response.json()["phone"] == "555-9999"


def test_delete_customer(client, customer):
    response = client.delete(f"/customers/{customer['id']}")
    assert response.status_code == 204
    response = client.get(f"/customers/{customer['id']}")
    assert response.status_code == 404