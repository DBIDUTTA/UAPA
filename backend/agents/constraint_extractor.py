from backend.schemas.constraints import ConstraintSet
from backend.services.agent_base import BaseAgent


class ConstraintExtractor(BaseAgent):

    prompt_file = "constraint_prompts.txt"

    def __init__(self):
        super().__init__(ConstraintSet)