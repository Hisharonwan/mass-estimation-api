from fastapi.testclient import TestClient
from app.main import app

def test_predict_endpoint():
    client = TestClient(app)
    response = client.post("/predict", json={"mtow":1000, "lug_d_mm":50, "lug_t_mm":10})
    assert response.status_code == 200
    body = response.json()
    assert "predicted_mass_g" in body
    assert isinstance(body["predicted_mass_g"], float)

def test_prediction_validation():
    client = TestClient(app)
    response = client.post("/predict", json={"mtow":-1000, "lug_d_mm":-80, "lug_t_mm":900})
    assert response.status_code == 422