from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ForecastResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int

    request_id: int

    expected_price: float

    confidence: float

    trend: str

    raw_forecast: dict

    created_at: datetime