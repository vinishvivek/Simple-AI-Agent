from openai import OpenAI
from config.settings import settings

class OpenAIClient:
    """Base OpenAI client class"""

    @staticmethod
    def setup_client():
        if not settings.openai_api_key:
            raise (ValueError("OpenAI API key is required in `.env` file."))

        return OpenAI(api_key=settings.openai_api_key)
