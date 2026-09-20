def test_create_supplier(client):
    response = client.post("/suppliers/", json={"name": "Global Foods", "phone": "555-0111"})
    assert response.status_code == 201
    assert response.json()["name"] == "Global Foods"


def test_create_supplier_missing_name_returns_422(client):
    response = client.post("/suppliers/", json={"phone": "555-0111"})
    assert response.status_code == 422


def test_list_suppliers(client, supplier):
    response = client.get("/suppliers/")
    assert response.status_code == 200
    ids = [item["id"] for item in response.json()]
    assert supplier["id"] in ids


def test_get_supplier(client, supplier):
    response = client.get(f"/suppliers/{supplier['id']}")
    assert response.status_code == 200


def test_get_nonexistent_supplier_returns_404(client):
    response = client.get("/suppliers/999999")
    assert response.status_code == 404


def test_update_supplier(client, supplier):
    response = client.put(f"/suppliers/{supplier['id']}", json={"name": "Global Foods Ltd"})
    assert response.status_code == 200
    assert response.json()["name"] == "Global Foods Ltd"


def test_delete_supplier(client, supplier):
    response = client.delete(f"/suppliers/{supplier['id']}")
    assert response.status_code == 204
    response = client.get(f"/suppliers/{supplier['id']}")
    assert response.status_code == 404