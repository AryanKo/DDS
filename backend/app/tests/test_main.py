from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_get_drugs():
    response = client.get("/api/v1/drugs/")
    assert response.status_code == 200
    assert response.json() == {"message": "Drug API is working"}
