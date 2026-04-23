from openai import OpenAI
from agents import Agent

from config.settings import settings
from prompt_instructions import INSTRUCTION_PROMPT

class FactCheckAgent(Agent):
    name: str = "FactCheckAgent"


    @staticmethod
    def create_agent():
        name: str = "FactCheckAgent"
        instructions: str = INSTRUCTION_PROMPT
        model: str = settings.openai_model
        Agent(
            name=name,
            instructions=instructions,
              model=model
        )