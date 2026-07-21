# from pathlib import Path

# from langchain_core.prompts import ChatPromptTemplate

# from backend.schemas.request import ProcurementIntent
# from backend.services.llm_factory import get_llm


# class PlannerAgent:

#     def __init__(self):

#         prompt_path = (
#             Path(__file__).parent.parent
#             / "prompts"
#             / "planner_prompt.txt"
#         )

#         self.system_prompt = prompt_path.read_text(encoding="utf-8")

#         self.llm = get_llm().with_structured_output(
#             ProcurementIntent
#         )

#         self.prompt = ChatPromptTemplate.from_messages(
#             [
#                 ("system", self.system_prompt),
#                 ("human", "{query}")
#             ]
#         )

#         self.chain = self.prompt | self.llm

#     def invoke(self, query: str) -> ProcurementIntent:

#         return self.chain.invoke(
#             {
#                 "query": query
#             }
#         )
from backend.schemas.request import ProcurementIntent
from backend.services.agent_base import BaseAgent


class PlannerAgent(BaseAgent):

    prompt_file = "planner_prompt.txt"

    def __init__(self):
        super().__init__(ProcurementIntent)