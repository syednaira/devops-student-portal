
from app import app

def test_homepage():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"DevOps Student Portal" in response.data

def test_health():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"

def test_application_info():
    client = app.test_client()
    response = client.get("/api/info")
    assert response.status_code == 200
    assert response.json["framework"] == "Flask"
