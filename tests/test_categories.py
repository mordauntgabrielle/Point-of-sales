def test_create_category(client):
    response = client.post("/categories/", json={"name": "Snacks", "description": "Chips and crackers"})
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Snacks"
    assert "id" in data


def test_create_category_missing_name_returns_422(client):
    response = client.post("/categories/", json={"description": "No name here"})
    assert response.status_code == 422


def test_create_duplicate_category_name_returns_400(client, category):
    response = client.post("/categories/", json={"name": category["name"]})
    assert response.status_code == 400


def test_list_categories(client, category):
    response = client.get("/categories/")
    assert response.status_code == 200
    names = [item["name"] for item in response.json()]
    assert category["name"] in names


def test_get_category(client, category):
    response = client.get(f"/categories/{category['id']}")
    assert response.status_code == 200
    assert response.json()["id"] == category["id"]


def test_get_nonexistent_category_returns_404(client):
    response = client.get("/categories/999999")
    assert response.status_code == 404


def test_update_category(client, category):
    response = client.put(f"/categories/{category['id']}", json={"name": "Updated Snacks"})
    assert response.status_code == 200
    assert response.json()["name"] == "Updated Snacks"


def test_update_nonexistent_category_returns_404(client):
    response = client.put("/categories/999999", json={"name": "Ghost"})
    assert response.status_code == 404


def test_delete_category(client, category):
    response = client.delete(f"/categories/{category['id']}")
    assert response.status_code == 204
    response = client.get(f"/categories/{category['id']}")
    assert response.status_code == 404


def test_delete_nonexistent_category_returns_404(client):
    response = client.delete("/categories/999999")
    assert response.status_code == 404