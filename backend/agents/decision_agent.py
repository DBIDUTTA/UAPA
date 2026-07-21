from backend.services.agent_base import BaseAgent

from backend.schemas.decision import ProcurementDecision


class DecisionAgent(BaseAgent):

    prompt_file = "decision_prompt.txt"

    def __init__(self):
        super().__init__(ProcurementDecision)