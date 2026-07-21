import json
from typing import Type, TypeVar

from pydantic import BaseModel, ValidationError

from backend.core.exceptions import OutputParserError

T = TypeVar("T", bound=BaseModel)


class OutputParser:
    """
    Parses and validates LLM outputs against a Pydantic schema.
    """

    @staticmethod
    def parse(response: str, schema: Type[T]) -> T:
        """
        Parse a JSON string into the given Pydantic schema.

        Args:
            response: Raw LLM response.
            schema: Pydantic model class.

        Returns:
            Validated Pydantic object.
        """
        try:
            data = json.loads(response)
        except json.JSONDecodeError as e:
            raise OutputParserError(
                f"Invalid JSON returned by LLM: {e}"
            ) from e

        try:
            return schema.model_validate(data)
        except ValidationError as e:
            raise OutputParserError(
                f"Schema validation failed:\n{e}"
            ) from e