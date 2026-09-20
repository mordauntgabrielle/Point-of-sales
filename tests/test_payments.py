def test_create_payment(client, sale):
    response = client.post(
        "/payments/",
        json={"sale_id": sale["id"], "amount": 25.50, "payment_method": "cash"},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["payment_method"] == "cash"
    assert float(data["amount"]) == 25.50


def test_create_payment_with_nonexistent_sale_returns_400(client):
    response = client.post(
        "/payments/",
        json={"sale_id": 999999, "amount": 10.00, "payment_method": "cash"},
    )
    assert response.status_code == 400


def test_create_payment_invalid_method_returns_422(client, sale):
    response = client.post(
        "/payments/",
        json={"sale_id": sale["id"], "amount": 10.00, "payment_method": "crypto"},
    )
    assert response.status_code == 422


def test_create_payment_negative_amount_returns_422(client, sale):
    response = client.post(
        "/payments/",
        json={"sale_id": sale["id"], "amount": -5, "payment_method": "cash"},
    )
    assert response.status_code == 422


def test_list_payments(client, sale):
    create_response = client.post(
        "/payments/",
        json={"sale_id": sale["id"], "amount": 15.00, "payment_method": "card"},
    )
    payment_id = create_response.json()["id"]
    response = client.get("/payments/")
    assert response.status_code == 200
    ids = [item["id"] for item in response.json()]
    assert payment_id in ids


def test_get_nonexistent_payment_returns_404(client):
    response = client.get("/payments/999999")
    assert response.status_code == 404


def test_update_payment(client, sale):
    create_response = client.post(
        "/payments/",
        json={"sale_id": sale["id"], "amount": 15.00, "payment_method": "card"},
    )
    payment_id = create_response.json()["id"]
    response = client.put(f"/payments/{payment_id}", json={"amount": 20.00})
    assert response.status_code == 200
    assert float(response.json()["amount"]) == 20.00


def test_delete_payment(client, sale):
    create_response = client.post(
        "/payments/",
        json={"sale_id": sale["id"], "amount": 15.00, "payment_method": "card"},
    )
    payment_id = create_response.json()["id"]
    response = client.delete(f"/payments/{payment_id}")
    assert response.status_code == 204
    response = client.get(f"/payments/{payment_id}")
    assert response.status_code == 404