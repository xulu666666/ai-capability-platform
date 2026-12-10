from fastapi.testclient import TestClient

from ai_capability_platform.main import app


client = TestClient(app)


def test_catalog_returns_all_three_asset_types():
    response = client.get("/v1/catalog")
    assert response.status_code == 200
    kinds = {item["kind"] for item in response.json()["items"]}
    assert kinds == {"capability", "solution", "agent"}


def test_catalog_can_filter_vehicle_capabilities():
    response = client.get("/v1/catalog?kind=capability")
    assert response.status_code == 200
    assert all(item["kind"] == "capability" for item in response.json()["items"])
    assert {item["serving_scene"] for item in response.json()["items"]} == {
        "vehicle_plate", "vehicle_vin"
    }


def test_portal_is_served():
    response = client.get("/")
    assert response.status_code == 200
    assert "AI Capability Hub" in response.text
