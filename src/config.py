"""Environment configuration loader."""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env from project root
env_path = Path(__file__).parent.parent / ".env"
load_dotenv(env_path)


class Config:
    """Bot and application configuration from environment variables."""

    # Bot Framework - Supports both BOT_ID/APP_ID and MICROSOFT_APP_ID naming
    APP_ID = os.getenv("APP_ID", os.getenv("BOT_ID", os.getenv("MICROSOFT_APP_ID", "")))
    APP_PASSWORD = os.getenv(
        "APP_PASSWORD",
        os.getenv("BOT_PASSWORD", os.getenv("MICROSOFT_APP_PASSWORD", "")),
    )

    # OpenAI
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    OPENAI_TEMPERATURE = float(os.getenv("OPENAI_TEMPERATURE", "0.7"))
    OPENAI_MAX_TOKENS = int(os.getenv("OPENAI_MAX_TOKENS", "1000"))

    # Server
    PORT = int(os.getenv("PORT", "3978"))
    HOST = os.getenv("HOST", "0.0.0.0")


config = Config()
