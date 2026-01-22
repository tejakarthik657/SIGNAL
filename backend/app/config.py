from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path

# Get the backend directory (parent of app directory)
BACKEND_DIR = Path(__file__).parent.parent

class Settings(BaseSettings):
    PROJECT_NAME: str = "SIGNAL"
    MONGODB_URL: str
    DATABASE_NAME: str = "signal_network"
    
    # Logic Settings
    MIN_CONFIDENCE_THRESHOLD: float = 0.2
    DEFAULT_SIGNAL_TTL: int = 3600  # 1 hour
    
    # Optional: Ollama Settings (for future LLM integration)
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    LLM_MODEL: str = "llama3.2:3b"
    
    model_config = SettingsConfigDict(
        env_file=str(BACKEND_DIR / ".env"),
        env_file_encoding='utf-8',
        extra="ignore"
    )

settings = Settings()
