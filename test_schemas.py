from backend.schemas.request import ProcurementRequestCreate

obj = ProcurementRequestCreate(
    domain="gaming_pc",
    raw_query="Build me a gaming PC under 1 lakh"
)

print(obj)