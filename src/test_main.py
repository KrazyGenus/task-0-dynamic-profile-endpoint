from fastapi.testclient import TestClient
from .main import app


client = TestClient(app)

def test_get_health():
    response = client.get("/health")
    assert response.status_code == 200


def test_get_me_endpoint():
    response = client.get("/me")
    assert response.status_code == 200
    assert response.content is not None
