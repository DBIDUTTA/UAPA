from pydantic import BaseModel, Field


class SearchTask(BaseModel):
    query: str


class ResearchPlan(BaseModel):
    search_tasks: list[SearchTask] = Field(default_factory=list)