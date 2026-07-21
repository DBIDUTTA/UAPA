from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq

from backend.config.settings import settings


def get_llm():

    provider = settings.LLM_PROVIDER.lower()

    if provider == "google":

        return ChatGoogleGenerativeAI(
            model=settings.LLM_MODEL,
            google_api_key=settings.GOOGLE_API_KEY.get_secret_value(),
            temperature=settings.TEMPERATURE,
            convert_system_message_to_human=True,
        )

    elif provider == "groq":

        return ChatGroq(
            model=settings.LLM_MODEL,
            api_key=settings.GROQ_API_KEY.get_secret_value(),
            temperature=settings.TEMPERATURE,
        )

    raise ValueError(f"Unsupported provider: {provider}")