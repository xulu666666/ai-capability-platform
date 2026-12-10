from fastapi import APIRouter, HTTPException

from ai_capability_platform.domain.capability import Capability
from ai_capability_platform.services.registry import registry

router = APIRouter(prefix="/capabilities", tags=["capabilities"])


@router.post("", response_model=Capability)
def register_capability(capability: Capability) -> Capability:
    if registry.get(capability.capability_id):
        raise HTTPException(status_code=409, detail="Capability already exists")
    return registry.register(capability)


@router.get("", response_model=list[Capability])
def list_capabilities() -> list[Capability]:
    return registry.list()


@router.get("/{capability_id}", response_model=Capability)
def get_capability(capability_id: str) -> Capability:
    capability = registry.get(capability_id)
    if capability is None:
        raise HTTPException(status_code=404, detail="Capability not found")
    return capability
