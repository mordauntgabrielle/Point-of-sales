def test_create_sale_item_deducts_stock_and_updates_sale_total(client, sale, stocked_product):
    response = client.post(
        "/sale-items/",
        json={"sale_id": sale["id"], "product_id": stocked_product["id"], "quantity": 3},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["quantity"] == 3
    assert float(data["unit_price"]) == float(stocked_product["price"])
    assert float(data["subtotal"]) == float(stocked_product["price"]) * 3

    inventory_list = client.get("/inventory/").json()
    record = next(item for item in inventory_list if item["product_id"] == stocked_product["id"])
    assert record["quantity"] == 47

    sale_response = client.get(f"/sales/{sale['id']}")
    assert float(sale_response.json()["total_amount"]) == float(stocked_product["price"]) * 3


def test_create_sale_item_with_nonexistent_sale_returns_400(client, stocked_product):
    response = client.post(
        "/sale-items/",
        json={"sale_id": 999999, "product_id": stocked_product["id"], "quantity": 1},
    )
    assert response.status_code == 400


def test_create_sale_item_with_nonexistent_product_returns_400(client, sale):
    response = client.post(
        "/sale-items/",
        json={"sale_id": sale["id"], "product_id": 999999, "quantity": 1},
    )
    assert response.status_code == 400


def test_create_sale_item_with_insufficient_stock_returns_400(client, sale, stocked_product):
    response = client.post(
        "/sale-items/",
        json={"sale_id": sale["id"], "product_id": stocked_product["id"], "quantity": 1000},
    )
    assert response.status_code == 400


def test_create_sale_item_zero_quantity_returns_422(client, sale, stocked_product):
    response = client.post(
        "/sale-items/",
        json={"sale_id": sale["id"], "product_id": stocked_product["id"], "quantity": 0},
    )
    assert response.status_code == 422


def test_update_sale_item_quantity_adjusts_stock_and_sale_total(client, sale, stocked_product):
    create_response = client.post(
        "/sale-items/",
        json={"sale_id": sale["id"], "product_id": stocked_product["id"], "quantity": 2},
    )
    sale_item_id = create_response.json()["id"]

    update_response = client.put(f"/sale-items/{sale_item_id}", json={"quantity": 5})
    assert update_response.status_code == 200
    assert float(update_response.json()["subtotal"]) == float(stocked_product["price"]) * 5

    inventory_list = client.get("/inventory/").json()
    record = next(item for item in inventory_list if item["product_id"] == stocked_product["id"])
    assert record["quantity"] == 45

    sale_response = client.get(f"/sales/{sale['id']}")
    assert float(sale_response.json()["total_amount"]) == float(stocked_product["price"]) * 5


def test_delete_sale_item_restores_stock_and_sale_total(client, sale, stocked_product):
    create_response = client.post(
        "/sale-items/",
        json={"sale_id": sale["id"], "product_id": stocked_product["id"], "quantity": 4},
    )
    sale_item_id = create_response.json()["id"]

    delete_response = client.delete(f"/sale-items/{sale_item_id}")
    assert delete_response.status_code == 204

    inventory_list = client.get("/inventory/").json()
    record = next(item for item in inventory_list if item["product_id"] == stocked_product["id"])
    assert record["quantity"] == 50

    sale_response = client.get(f"/sales/{sale['id']}")
    assert float(sale_response.json()["total_amount"]) == 0


def test_get_nonexistent_sale_item_returns_404(client):
    response = client.get("/sale-items/999999")
    assert response.status_code == 404


def test_list_sale_items(client, sale, stocked_product):
    client.post("/sale-items/", json={"sale_id": sale["id"], "product_id": stocked_product["id"], "quantity": 1})
    response = client.get("/sale-items/")
    assert response.status_code == 200
    assert len(response.json()) >= 1