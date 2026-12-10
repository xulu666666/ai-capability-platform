from ai_capability_platform.domain.capability import Capability


class InMemoryCapabilityRegistry:
    """Temporary adapter; replace with persistent storage in the next phase."""

    def __init__(self) -> None:
        self._items: dict[str, Capability] = {}

    def register(self, capability: Capability) -> Capability:
        self._items[capability.capability_id] = capability
        return capability

    def get(self, capability_id: str) -> Capability | None:
        return self._items.get(capability_id)

    def list(self) -> list[Capability]:
        return list(self._items.values())


registry = InMemoryCapabilityRegistry()
