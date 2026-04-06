from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_predict_endpoint():
    payload = {"text": "You are stupid"}
    response = client.post("/predict", json=payload)

    assert response.status_code == 200

    data = response.json()
    assert "label" in data
    assert "confidence" in data
    assert data["label"] in ["toxic", "non-toxic"]
    assert 0.0 <= data["confidence"] <= 1.0


def test_predict_invalid_input():
    payload = {"text": ""}
    response = client.post("/predict", json=payload)

    assert response.status_code == 422