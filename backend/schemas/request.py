from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ProcurementRequestCreate(BaseModel):
    domain: str = Field(..., examples=["gaming_pc"])
    raw_query: str


class ProcurementRequestResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    domain: str
    raw_query: str
    status: str

    created_at: datetime
    updated_at: datetime