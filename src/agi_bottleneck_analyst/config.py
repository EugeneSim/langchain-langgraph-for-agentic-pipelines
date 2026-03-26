from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    groq_api_key: str = Field(default="")
    groq_model: str = Field(default="llama-3.1-70b-versatile")
    groq_max_tokens: int = Field(default=350)
    groq_temperature: float = Field(default=0.1)
    llm_timeout_seconds: int = Field(default=20)
    min_evidence_score: float = Field(default=0.45)

    model_config = SettingsConfigDict(env_prefix="", extra="ignore", env_file=".env")


def get_settings() -> Settings:
    return Settings()

