from ai_capability_platform.main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_register_and_list_capability() -> None:
    payload = {
        "capability_id": "demo.ocr.text-recognition",
        "name": "Text Recognition",
        "category": "ocr",
        "task": "text_recognition",
    }
    created = client.post("/v1/capabilities", json=payload)
    assert created.status_code == 200
    listed = client.get("/v1/capabilities")
    assert listed.status_code == 200
    assert listed.json()[0]["capability_id"] == payload["capability_id"]
