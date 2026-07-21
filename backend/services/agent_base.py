from abc import ABC
from pathlib import Path

from langchain_core.prompts import ChatPromptTemplate

from backend.services.llm_factory import get_llm


class BaseAgent(ABC):

    prompt_file = ""

    def __init__(self, schema):

        prompt_path = (
            Path(__file__).parent.parent
            / "prompts"
            / self.prompt_file
        )

        system_prompt = prompt_path.read_text(encoding="utf-8")

        self.llm = get_llm().with_structured_output(schema)

        self.prompt = ChatPromptTemplate.from_messages(
            [
                ("system", system_prompt),
                ("human", "{context}")
            ]
        )

        self.chain = self.prompt | self.llm

    def invoke(self, context: dict):
        return self.chain.invoke(
            {
                "context": context
            }
        )