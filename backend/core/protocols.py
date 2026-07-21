from typing import Protocol, Any


class DomainPlugin(Protocol):
    """
    Every procurement domain must implement this interface.
    """

    name: str

    def extract_constraints(
        self,
        user_query: str,
        intent: dict,
    ) -> dict:
        ...

    def compatibility_rules(
        self,
        products: list[dict],
    ) -> dict:
        ...

    def ranking_rules(
        self,
        candidates: list[dict],
    ) -> list[dict]:
        ...

    def research_queries(
        self,
        intent: dict,
    ) -> list[str]:
        ...