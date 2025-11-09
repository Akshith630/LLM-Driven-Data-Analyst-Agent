"""
Configuration module for loading environment variables and model settings.
"""

import os
from typing import Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    """Configuration class for managing app settings."""
    
    # OpenAI Configuration
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4o")
    OPENAI_TEMPERATURE: float = float(os.getenv("OPENAI_TEMPERATURE", "0.7"))
    
    # App Configuration
    MAX_CONVERSATION_HISTORY: int = 10  # Number of previous messages to include in context
    MAX_CODE_LENGTH: int = 2000  # Maximum length of generated code
    ALLOWED_MODULES: list[str] = [
        "pandas",
        "numpy",
        "plotly",
        "plotly.express",
        "plotly.graph_objects",
    ]
    
    @classmethod
    def validate(cls) -> None:
        """Validate that required configuration is present."""
        if not cls.OPENAI_API_KEY:
            raise ValueError(
                "OPENAI_API_KEY is not set. Please create a .env file with your API key."
            )
    
    @classmethod
    def get_model_config(cls) -> dict:
        """Get model configuration dictionary."""
        return {
            "model": cls.OPENAI_MODEL,
            "temperature": cls.OPENAI_TEMPERATURE,
        }

