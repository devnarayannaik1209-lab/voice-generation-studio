from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_synthesize_requires_text_and_voice():
    response = client.post("/speech/synthesize", json={"text": "Hello", "voice_id": "demo"})
    assert response.status_code == 200
    assert response.json()["text"] == "Hello"
