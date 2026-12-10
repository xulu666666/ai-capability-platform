from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

from ai_capability_platform.api.catalog import router as catalog_router
from ai_capability_platform.api.capabilities import router as capabilities_router
from ai_capability_platform.api.health import router as health_router
from ai_capability_platform.api.vehicle_ocr import router as vehicle_ocr_router

app = FastAPI(title="AI Capability Platform", version="0.3.0")
app.include_router(health_router)
app.include_router(capabilities_router, prefix="/v1")
app.include_router(catalog_router, prefix="/v1")
app.include_router(vehicle_ocr_router, prefix="/v1")


@app.get("/", include_in_schema=False)
def portal() -> FileResponse:
    page = Path(__file__).resolve().parents[2] / "web" / "index.html"
    return FileResponse(page, media_type="text/html")
