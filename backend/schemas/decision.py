# from datetime import datetime

# from pydantic import BaseModel, ConfigDict


# class DecisionResponse(BaseModel):
#     model_config = ConfigDict(from_attributes=True)

#     id: int

#     request_id: int

#     decision: str

#     confidence: float

#     reasoning: dict

#     created_at: datetime
from pydantic import BaseModel

from backend.schemas.ranking import RankedProduct


class ProcurementDecision(BaseModel):

    recommended_product: RankedProduct

    justification: str

    alternatives: list[RankedProduct]