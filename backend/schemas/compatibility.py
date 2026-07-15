from datetime import datetime

from pydantic import BaseModel, ConfigDict


class CompatibilityResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int

    request_id: int

    is_compatible: bool

    issues: dict

    checked_graph: list

    created_at: datetime