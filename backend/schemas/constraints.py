from typing import Optional

from pydantic import BaseModel


class HardConstraints(BaseModel):
    budget: Optional[int] = None
    brand: Optional[str] = None
    model: Optional[str] = None
    vendor: Optional[str] = None
    quantity: Optional[int] = None


class SoftConstraints(BaseModel):
    purpose: Optional[str] = None
    preferences: list[str] = []


class ConstraintSet(BaseModel):
    hard_constraints: HardConstraints
    soft_constraints: SoftConstraints