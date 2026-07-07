from abc import ABC
from src.llm.base import BaseLLMClient

class BaseAgent(ABC):
    """Abstract Base Class for all intelligent agents in the system."""
    
    def __init__(self, llm_client: BaseLLMClient):
        self.llm = llm_client
