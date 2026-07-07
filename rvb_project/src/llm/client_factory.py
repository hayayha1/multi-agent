from src.llm.base import BaseLLMClient
from src.llm.openai_client import OpenAIClient
from src.config import settings
from src.utils.logging import get_logger

logger = get_logger("client_factory")

class LLMClientFactory:
    """Factory to create LLM clients dynamically based on model name strings."""
    
    @staticmethod
    def create(model_name: str) -> BaseLLMClient:
        if model_name.startswith("gpt-"):
            if not settings.openai_api_key:
                raise ValueError("OPENAI_API_KEY is not set in settings or environment.")
            return OpenAIClient(api_key=settings.openai_api_key, model_name=model_name)
        elif model_name.startswith("claude-"):
            # Placeholder for AnthropicClient implementation
            # return AnthropicClient(api_key=settings.anthropic_api_key, model_name=model_name)
            logger.warning(f"Anthropic requested but using OpenAI fallback for {model_name}")
            return OpenAIClient(api_key=settings.openai_api_key, model_name="gpt-4o")
        else:
            logger.warning(f"Unknown model prefix for '{model_name}'. Defaulting to OpenAI (gpt-3.5-turbo).")
            return OpenAIClient(api_key=settings.openai_api_key, model_name="gpt-3.5-turbo")
