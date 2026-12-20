from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_missing_product_returns_404():
    response=client.get("/products/999")
    assert response.status_code==404