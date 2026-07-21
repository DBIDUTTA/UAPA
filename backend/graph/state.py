from pydantic import BaseModel, Field

from backend.schemas.constraints import ConstraintSet
from backend.schemas.decision import ProcurementDecision
from backend.schemas.product import Product
from backend.schemas.research import ResearchPlan
from backend.schemas.request import ProcurementIntent
from backend.schemas.ranking import RankedProduct


class GraphState(BaseModel):

    user_query: str

    procurement_intent: ProcurementIntent | None = None

    constraints: ConstraintSet | None = None

    research_plan: ResearchPlan | None = None

    official_urls: list[str] = Field(default_factory=list)

    products: list[Product] = Field(default_factory=list)

    marketplace_products: list[Product] = Field(default_factory=list)

    ranked_products: list[RankedProduct] = Field(default_factory=list)

    final_recommendation: ProcurementDecision | None = None

    error: str | None = None