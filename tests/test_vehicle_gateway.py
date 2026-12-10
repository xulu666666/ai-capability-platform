from fastapi.testclient import TestClient

from ai_capability_platform.main import app


client = TestClient(app)


def test_vehicle_gateway_routes_are_registered():
    paths = {route.path for route in app.routes}
    assert "/v1/vehicle/plate/recognize" in paths
    assert "/v1/vehicle/vin/recognize" in paths


def test_catalog_exposes_shared_yqtx_text_model():
    response = client.get("/v1/catalog?kind=capability")
    assert response.status_code == 200
    items = response.json()["items"]
    assert {item["model"] for item in items} == {"yqtx-text"}
    assert {item["endpoint"] for item in items} == {
        "/v1/vehicle/plate/recognize", "/v1/vehicle/vin/recognize"
    }
