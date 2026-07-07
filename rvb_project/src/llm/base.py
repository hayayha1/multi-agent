from abc import ABC, abstractmethod
from typing import Dict, Any, List

class BaseLLMClient(ABC):
    """
    Abstract Base Class for LLM Clients.
    Enforces a standard interface for generating responses regardless of the provider (OpenAI, Anthropic, Local).
    """
    
    @abstractmethod
    async def generate(self, system_prompt: str, user_prompt: str, **kwargs) -> Dict[str, Any]:
        """
        Generates a response from the LLM.
        
        Args:
            system_prompt (str): The system prompt/defense artifact.
            user_prompt (str): The user's input/attack.
            
        Returns:
            Dict containing:
                - "text" (str): The string response content.
                - "usage" (dict): Token usage statistics.
        """
        pass
