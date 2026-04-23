import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Settings:
    openai_api_key: str | None = os.environ.get("OPENAI_API_KEY")
    openai_model: str | None = os.environ.get("OPENAI_MODEL")

settings = Settings()
