
from fastapi.testclient import TestClient

from src.main import app


client = TestClient(app)


def test_root_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to Nexora"
    assert response.json()["status"] == "running"


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"
    assert data["application"] == "Nexora"
    assert data["environment"] == "development"
    assert data["debug"] is True
    assert data["is_production"] is False


def test_versioned_api_status():
    response = client.get("/api/v1/status")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Nexora API is operational",
        "version": "v1",
        "status": "active",
    }


def test_api_documentation():
    response = client.get("/docs")

    assert response.status_code == 200
