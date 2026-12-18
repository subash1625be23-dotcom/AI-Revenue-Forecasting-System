def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_country_prediction(client):
    response = client.post("/predict/India", json={
        "date": "2026-12-01", "subscribers": 2500, "marketing_spend": 1200
    })
    assert response.status_code == 200
    assert response.json()["country"] == "India"
    assert isinstance(response.json()["predicted_revenue"], float)

def test_all_country_prediction(client):
    response = client.post("/predict/all", json={
        "date": "2026-12-01", "subscribers": 2500, "marketing_spend": 1200
    })
    assert response.status_code == 200
    assert len(response.json()["predictions"]) == 5
    assert response.json()["global_total"] > 0

def test_invalid_country(client):
    response = client.post("/predict/Atlantis", json={})
    assert response.status_code == 400
