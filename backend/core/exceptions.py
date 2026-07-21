class UAPAException(Exception):
    """Base exception."""


class ConfigurationError(UAPAException):
    pass


class PlannerError(UAPAException):
    pass


class ConstraintExtractionError(UAPAException):
    pass


class ResearchError(UAPAException):
    pass


class CompatibilityError(UAPAException):
    pass


class RankingError(UAPAException):
    pass


class ForecastError(UAPAException):
    pass


class DecisionError(UAPAException):
    pass


class DomainError(UAPAException):
    pass

class PromptNotFoundError(Exception):
    pass


class PromptFormattingError(Exception):
    pass

class OutputParserError(Exception):
    """Raised when LLM output cannot be parsed or validated."""
    pass