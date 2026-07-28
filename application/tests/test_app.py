from fastapi.testclient import TestClient
from application.main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "ML Model is up!"}

def test_predict():
    response = client.post("/predict", json={"x": 5.0})
    assert response.status_code == 200
    data = response.json()
    assert "prediction" in data
    assert abs(data["prediction"] - 10.0) < 1e-4

