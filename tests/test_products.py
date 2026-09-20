def test_list_products(client, auth_headers):
    response = client.get("/products", headers=auth_headers)
    assert response.status_code == 200

def test_create_product(client, auth_headers):
    product_data = {
        "product_name": "Test Product",
        "barcode": "123456789",
        "selling_price": 9.99,
        "category_id": 1,
        "supplier_id": 1,
        "reorder_level": 10,
        "in_stock": 100
    }
    response = client.post("/products", json=product_data,
    headers=auth_headers)
    assert response.status_code == 201
