from __future__ import annotations

import os
from typing import Any

import httpx
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

router = APIRouter(prefix="/vehicle", tags=["vehicle-capabilities"])


class VehicleOcrRequest(BaseModel):
    image_base64: str = Field(min_length=32)
    request_id: str | None = None
    options: dict[str, Any] = Field(default_factory=dict)


async def _forward(scene: str, request: VehicleOcrRequest) -> dict[str, Any]:
    base_url = os.getenv("SERVING_BASE_URL", "http://localhost:8001").rstrip("/")
    timeout = float(os.getenv("SERVING_TIMEOUT_SECONDS", "30"))
    try:
        async with httpx.AsyncClient(timeout=timeout) as client:
            response = await client.post(
                f"{base_url}/v1/ocr/{scene}",
                json=request.model_dump(),
            )
    except httpx.TimeoutException as exc:
        raise HTTPException(status_code=504, detail="Model serving request timed out") from exc
    except httpx.HTTPError as exc:
        raise HTTPException(status_code=502, detail="Model serving is unavailable") from exc

    if response.status_code >= 400:
        try:
            detail = response.json()
        except ValueError:
            detail = {"message": response.text[:500]}
        raise HTTPException(status_code=response.status_code, detail=detail)
    return response.json()


@router.post("/plate/recognize")
async def recognize_plate(request: VehicleOcrRequest):
    return await _forward("plate", request)


@router.post("/vin/recognize")
async def recognize_vin(request: VehicleOcrRequest):
    return await _forward("vin", request)
