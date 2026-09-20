def test_create_sale(client, user, customer):
    response = client.post("/sales/", json={"user_id": user["id"], "customer_id": customer["id"]})
    assert response.status_code == 201
    data = response.json()
    assert data["status"] == "completed"
    assert float(data["total_amount"]) == 0
    assert data["sale_items"] == []


def test_create_sale_without_customer(client, user):
    response = client.post("/sales/", json={"user_id": user["id"]})
    assert response.status_code == 201
    assert response.json()["customer_id"] is None


def test_create_sale_missing_user_id_returns_422(client):
    response = client.post("/sales/", json={})
    assert response.status_code == 422


def test_create_sale_with_nonexistent_user_returns_400(client):
    response = client.post("/sales/", json={"user_id": 999999})
    assert response.status_code == 400


def test_create_sale_with_nonexistent_customer_returns_400(client, user):
    response = client.post("/sales/", json={"user_id": user["id"], "customer_id": 999999})
    assert response.status_code == 400


def test_create_sale_invalid_status_returns_422(client, user):
    response = client.post("/sales/", json={"user_id": user["id"], "status": "refunded"})
    assert response.status_code == 422


def test_list_sales(client, sale):
    response = client.get("/sales/")
    assert response.status_code == 200
    ids = [item["id"] for item in response.json()]
    assert sale["id"] in ids


def test_get_sale(client, sale):
    response = client.get(f"/sales/{sale['id']}")
    assert response.status_code == 200


def test_get_nonexistent_sale_returns_404(client):
    response = client.get("/sales/999999")
    assert response.status_code == 404


def test_update_sale_status(client, sale):
    response = client.put(f"/sales/{sale['id']}", json={"status": "cancelled"})
    assert response.status_code == 200
    assert response.json()["status"] == "cancelled"


def test_delete_sale(client, sale):
    response = client.delete(f"/sales/{sale['id']}")
    assert response.status_code == 204
    response = client.get(f"/sales/{sale['id']}")
    assert response.status_code == 404