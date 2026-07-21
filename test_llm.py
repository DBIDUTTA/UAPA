# from backend.services.llm_factory import get_llm

# llm = get_llm()

# print(llm.invoke("Say hello"))
from backend.config.settings import settings
from backend.services.llm_factory import get_llm

print("Model:", settings.LLM_MODEL)
print("API Key Prefix:", settings.GOOGLE_API_KEY.get_secret_value()[:10])

llm = get_llm()

response = llm.invoke("Say hello")

print(response)