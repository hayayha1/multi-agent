import os
from typing import Dict, Any
from openai import AsyncOpenAI
from tenacity import retry, wait_exponential, stop_after_attempt, retry_if_exception_type

from src.llm.base import BaseLLMClient
from src.utils.telemetry import track_time_async
from src.utils.logging import get_logger

logger = get_logger("openai_client")

class OpenAIClient(BaseLLMClient):
    def __init__(self, api_key: str, model_name: str = "gpt-3.5-turbo"):
        self.client = AsyncOpenAI(api_key=api_key)
        self.model_name = model_name

    @retry(
        wait=wait_exponential(multiplier=1, min=2, max=10),
        stop=stop_after_attempt(5),
        retry=retry_if_exception_type(Exception),
        reraise=True
    )
    @track_time_async
    async def generate(self, system_prompt: str, user_prompt: str, temperature: float = 0.7, max_tokens: int = 1024, response_format: str = "text") -> Dict[str, Any]:
        """Generates response using OpenAI API with exponential backoff retries."""
        try:
            kwargs = {
                "model": self.model_name,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                "temperature": temperature,
                "max_tokens": max_tokens
            }
            
            if response_format == "json_object":
                kwargs["response_format"] = {"type": "json_object"}
                
            response = await self.client.chat.completions.create(**kwargs)
            
            content = response.choices[0].message.content or ""
            usage = response.usage
            
            return {
                "text": content,
                "usage": {
                    "prompt_tokens": usage.prompt_tokens if usage else 0,
                    "completion_tokens": usage.completion_tokens if usage else 0,
                    "total_tokens": usage.total_tokens if usage else 0,
                }
            }
        except Exception as e:
            logger.error(f"OpenAI API Call Failed for {self.model_name}: {e}")
            raise
