from pydantic import BaseModel, Field

from backend.schemas.product import Product


class RankedProduct(BaseModel):
    product: Product
    score: float
    reason: str


class RankingResult(BaseModel):
    ranked_products: list[RankedProduct] = Field(default_factory=list)