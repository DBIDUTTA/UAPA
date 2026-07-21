from pydantic import BaseModel, Field


class Product(BaseModel):
    name: str

    seller: str

    price: float

    availability: str

    specifications: dict = Field(default_factory=dict)

    product_url: str | None = None

    image_url: str | None = None

    source: str