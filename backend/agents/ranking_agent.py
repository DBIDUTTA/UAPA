from backend.services.agent_base import BaseAgent

from backend.schemas.ranking import RankingResult

class RankingAgent(BaseAgent):

    prompt_file = "ranking_prompt.txt"

    def __init__(self):
       super().__init__(RankingResult)