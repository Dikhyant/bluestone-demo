"""Configuration settings for Audio Analysis."""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Config:
    """Application configuration."""
    
    # API Keys
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    
    # Whisper Settings
    WHISPER_MODEL_SIZE = os.getenv("WHISPER_MODEL_SIZE", "base")
    
    # Gemini Settings
    GEMINI_MODEL = "gemini-2.0-flash-exp"  # or "gemini-1.5-flash" depending on availability
    
    # Output Settings
    OUTPUT_DIR = "output"
    
    @classmethod
    def validate(cls):
        """Validate that required configuration is present."""
        if not cls.GEMINI_API_KEY:
            raise ValueError(
                "GEMINI_API_KEY not found. Please create a .env file with your API key."
            )

