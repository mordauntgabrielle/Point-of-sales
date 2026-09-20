import os
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker 
from sqlalchemy.pool import StaticPool

os.environ["DATABASE_URL"] = "sqlite://"

from app.database import Base, get_db
from app.main import app
# Import all models to register them with Base
from app.model.users import User
from app.model.products import Product
from app.model.customers import Customer
from app.model.categories import Category
from app.model.suppliers import Supplier
from app.model.sales import Sale
from app.model.sale_items import SaleItem
from app.model.payments import Payment
from app.model.receipts import Receipt

engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, 
poolclass=StaticPool)

TestingSessionLocal = sessionmaker(bind=engine)

@pytest.fixture
def client():
    Base.metadata.create_all(bind=engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    yield TestClient(app) 

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=engine)

@pytest.fixture
def test_user(client):
    user_data = {
        "username": "testuser",
        "email": "testuser@example.com",
        "password": "testpassword"
    }
    client.post("/auth/register", json=user_data)
    return user_data

@pytest.fixture
def auth_headers(client, test_user):
    response = client.post("/auth/login", data={
        "username": test_user["username"],
        "password": test_user["password"]
    })
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


