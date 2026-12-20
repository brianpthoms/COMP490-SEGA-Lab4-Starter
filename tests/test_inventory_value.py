from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_inventory_value_accounts_for_quantity():
    response=client.get("/inventory/value")
    assert response.status_code==200
    assert response.json()["total_value"]==70.0