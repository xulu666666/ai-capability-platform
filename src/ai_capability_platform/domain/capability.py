from typing import Any, Literal

from pydantic import BaseModel, Field

CapabilityStatus = Literal["draft", "testing", "published", "deprecated", "disabled"]


class Capability(BaseModel):
    capability_id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    description: str = ""
    category: str = Field(min_length=1)
    version: str = "0.1.0"
    task: str = Field(min_length=1)
    endpoint: str | None = None
    input_schema: dict[str, Any] = Field(default_factory=dict)
    output_schema: dict[str, Any] = Field(default_factory=dict)
    status: CapabilityStatus = "draft"
    owner: str = ""
    tags: list[str] = Field(default_factory=list)
