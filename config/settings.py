import os
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
    openai_api_key: str
    chroma_persistent_path: str = "./data/embeddings"
    redis_url: str = "redis://localhost:6379/0"
    embedding_model: str = "all-MiniLM-L6-v2"
    max_memory_context: int = 10
    
    model_config = {
        "extra": "ignore",  # FIX: Allow extra env vars
        "env_file": ".env",
        "env_file_encoding": "utf-8"
    }

settings = Settings()