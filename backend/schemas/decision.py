from datetime import datetime

from pydantic import BaseModel, ConfigDict


class DecisionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int

    request_id: int

    decision: str

    confidence: float

    reasoning: dict

    created_at: datetime