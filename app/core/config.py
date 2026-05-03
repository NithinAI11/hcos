import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "HCOS"
    VERSION: str = "1.0.0"
    ENVIRONMENT: str = "development"
    LOG_LEVEL: str = "INFO"
    
    # LLM Settings
    DEFAULT_LLM_PROVIDER: str = "groq"
    GROQ_API_KEY: str = ""
    OLLAMA_API_KEY: str = ""
    
    # Database Settings
    DATABASE_URL: str = "sqlite+aiosqlite:///./hcos.db" # Fallback for local testing

    class Config:
        env_file = ".env"
        env_file_encoding = 'utf-8'

settings = Settings()