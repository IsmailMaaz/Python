from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_repo_validation():
    response = client.post("/repositories", json={})
    assert response.status_code == 422
