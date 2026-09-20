from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_read_root():
    endpoint = "/" #arrange
    response = client.get(endpoint) #act
    assert response.status_code == 200 #assert