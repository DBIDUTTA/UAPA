from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ProductResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int

    request_id: int

    name: str

    seller: str

    price: float

    availability: str

    specifications: dict

    product_url: str | None = None

    image_url: str | None = None

    created_at: datetime