from backend.services.agent_base import BaseAgent
from backend.schemas.request import ProcurementIntent


class DummyAgent(BaseAgent):
    prompt_file = "planner_prompt.txt"


agent = DummyAgent()

result = agent.invoke(
    ProcurementIntent,
    query="Gaming PC under ₹100000"
)

print(result)