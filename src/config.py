"""Configuration management for Aviation RAG Chat."""
import os
from pathlib import Path
from typing import Optional
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Settings(BaseSettings):
    """Application settings."""
    
    # LLM Configuration
    openai_api_key: Optional[str] = None
    anthropic_api_key: Optional[str] = None
    llm_provider: str = "ollama"  # Default to open-source
    llm_model: str = "llama2"
    ollama_base_url: str = "http://localhost:11434"
    
    # Embedding Configuration
    embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    
    # Vector Store Configuration
    vector_store_path: Path = Path("./data/vector_store")
    
    # Chunking Configuration - Optimized for 400-page documents
    chunk_size: int = 1000  # Larger chunks for better context
    chunk_overlap: int = 200  # More overlap for large documents
    
    # Retrieval Configuration
    top_k: int = 5
    similarity_threshold: float = 0.7
    
    # API Configuration
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    debug: bool = False
    
    class Config:
        env_file = ".env"
        case_sensitive = False
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Create necessary directories
        self.vector_store_path.mkdir(parents=True, exist_ok=True)
        Path("./data").mkdir(parents=True, exist_ok=True)
        Path("./logs").mkdir(parents=True, exist_ok=True)


# Global settings instance
settings = Settings()