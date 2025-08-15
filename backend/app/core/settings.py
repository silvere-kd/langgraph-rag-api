# backend/app/core/settings.py

from pydantic_settings import BaseSettings
from pydantic import Field
from typing import List

class Settings(BaseSettings):
    # LLM
    llm_provider: str = Field(default="ollama")
    llm_model: str = Field(default="llama3.2")
    ollama_base_url: str = Field(default="http://ollama:11434")
    openai_api_key: str | None = Field(default=None)

    # Embeddings
    embedding_model: str = Field(default="sentence-transformers/all-MiniLM-L6-v2")

    # DB
    database_url: str = Field(default="sqlite:///./rag_state.db")

    # CORS
    cors_allow_origins: List[str] = Field(default_factory=lambda: ["*"])

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
