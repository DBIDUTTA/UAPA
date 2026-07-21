from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ProcurementRequestCreate(BaseModel):
    domain: str | None = None
    raw_query: str


class ProcurementRequestResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    domain: str
    raw_query: str
    status: str

    created_at: datetime
    updated_at: datetime 

class ProcurementIntent(BaseModel):
    domain: str

    budget: int | None = None

    purpose: str | None = None

    urgency: str | None = None