from fastapi import FastAPI

from ai_capability_platform.api.health import router as health_router
from ai_capability_platform.api.capabilities import router as capabilities_router

app = FastAPI(title="AI Capability Platform", version="0.1.0")
app.include_router(health_router)
app.include_router(capabilities_router, prefix="/v1")
