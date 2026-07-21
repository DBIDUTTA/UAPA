from backend.schemas.research import ResearchPlan
from backend.services.agent_base import BaseAgent


class ResearchAgent(BaseAgent):

    prompt_file = "research_prompt.txt"

    def __init__(self):
        super().__init__(ResearchPlan)