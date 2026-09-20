def test_create_receipt(client, sale):
    response = client.post("/receipts/", json={"sale_id": sale["id"], "receipt_number": "RCPT-0001"})
    assert response.status_code == 201
    assert response.json()["receipt_number"] == "RCPT-0001"


def test_create_receipt_with_nonexistent_sale_returns_400(client):
    response = client.post("/receipts/", json={"sale_id": 999999, "receipt_number": "RCPT-0002"})
    assert response.status_code == 400


def test_create_second_receipt_for_same_sale_returns_400(client, sale):
    client.post("/receipts/", json={"sale_id": sale["id"], "receipt_number": "RCPT-0003"})
    response = client.post("/receipts/", json={"sale_id": sale["id"], "receipt_number": "RCPT-0004"})
    assert response.status_code == 400


def test_create_receipt_with_duplicate_number_returns_400(client, sale, user, customer):
    client.post("/receipts/", json={"sale_id": sale["id"], "receipt_number": "RCPT-DUPLICATE"})
    other_sale = client.post("/sales/", json={"user_id": user["id"], "customer_id": customer["id"]}).json()
    response = client.post("/receipts/", json={"sale_id": other_sale["id"], "receipt_number": "RCPT-DUPLICATE"})
    assert response.status_code == 400


def test_get_nonexistent_receipt_returns_404(client):
    response = client.get("/receipts/999999")
    assert response.status_code == 404


def test_list_receipts(client, sale):
    create_response = client.post("/receipts/", json={"sale_id": sale["id"], "receipt_number": "RCPT-0005"})
    receipt_id = create_response.json()["id"]
    response = client.get("/receipts/")
    assert response.status_code == 200
    ids = [item["id"] for item in response.json()]
    assert receipt_id in ids


def test_update_receipt(client, sale):
    create_response = client.post("/receipts/", json={"sale_id": sale["id"], "receipt_number": "RCPT-0006"})
    receipt_id = create_response.json()["id"]
    response = client.put(f"/receipts/{receipt_id}", json={"receipt_number": "RCPT-0006-B"})
    assert response.status_code == 200
    assert response.json()["receipt_number"] == "RCPT-0006-B"


def test_delete_receipt(client, sale):
    create_response = client.post("/receipts/", json={"sale_id": sale["id"], "receipt_number": "RCPT-0007"})
    receipt_id = create_response.json()["id"]
    response = client.delete(f"/receipts/{receipt_id}")
    assert response.status_code == 204
    response = client.get(f"/receipts/{receipt_id}")
    assert response.status_code == 404