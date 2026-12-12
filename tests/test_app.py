from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["service"] == "inventory"

def test_rejects_non_positive_quantity():
    response = client.post("/reservations", json={"product_id": "sku-100", "quantity": 0})
    assert response.status_code == 400
