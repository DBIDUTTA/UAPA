from functools import lru_cache
from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parent.parent.parent


class Settings(BaseSettings):
    """
    Centralized application configuration.
    Everything in the project should import only this class.
    """

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # --------------------------------------------------
    # Application
    # --------------------------------------------------
    APP_NAME: str = "Universal Autonomous Procurement Agent"
    APP_VERSION: str = "1.0.0"
    ENVIRONMENT: str = "development"
    DEBUG: bool = True

    # --------------------------------------------------
    # API
    # --------------------------------------------------
    API_PREFIX: str = "/api/v1"

    # --------------------------------------------------
    # Database
    # --------------------------------------------------
    DATABASE_URL: str = "sqlite:///./uapa.db"

    # --------------------------------------------------
    # LLM
    # --------------------------------------------------

    LLM_PROVIDER: str = "google"

    LLM_MODEL: str = "gemini-2.5-flash"

    TEMPERATURE: float = 0.2

    GOOGLE_API_KEY: SecretStr | None = None

    GROQ_API_KEY: SecretStr | None = None

    # --------------------------------------------------
    # Search
    # --------------------------------------------------

    TAVILY_API_KEY: SecretStr = SecretStr("")

    SEARCH_PROVIDER: str = "tavily"

    # --------------------------------------------------
    # Forecasting
    # --------------------------------------------------
    FORECAST_DAYS: int = 30

    # --------------------------------------------------
    # Monitoring
    # --------------------------------------------------
    MONITOR_INTERVAL_HOURS: int = 6

    # --------------------------------------------------
    # Logging
    # --------------------------------------------------
    LOG_LEVEL: str = "INFO"


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()