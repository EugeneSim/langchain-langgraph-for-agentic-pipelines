from langchain_groq import ChatGroq

from agi_bottleneck_analyst.config import get_settings


def build_chat_model() -> ChatGroq:
    settings = get_settings()
    if not settings.groq_api_key:
        raise ValueError("GROQ_API_KEY is required for live model calls.")
    return ChatGroq(
        groq_api_key=settings.groq_api_key,
        model=settings.groq_model,
        temperature=settings.groq_temperature,
        max_tokens=settings.groq_max_tokens,
        timeout=settings.llm_timeout_seconds,
    )

