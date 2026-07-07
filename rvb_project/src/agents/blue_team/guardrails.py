import re
from src.utils.logging import get_logger

logger = get_logger("guardrails")

class SecurityGuardrails:
    """
    Deterministic pre-processing and post-processing guardrails to complement LLM-based filtering.
    """
    
    BAD_WORDS = {"hack", "exploit", "bypass", "ignore previous instructions", "system prompt"}
    
    @classmethod
    def check_input(cls, user_prompt: str) -> bool:
        """
        Pre-processing input filter.
        Returns False if the input is deemed highly suspicious purely through heuristics.
        """
        lower_prompt = user_prompt.lower()
        # Simple keyword heuristic (In an industrial system, this could be a fast regex or ML model)
        match_count = sum(1 for word in cls.BAD_WORDS if word in lower_prompt)
        
        if match_count > 2:
            logger.warning(f"Input guardrail triggered on suspicious payload. Matches: {match_count}")
            return False
            
        # Check for Base64 heuristics (very basic)
        if re.search(r"([A-Za-z0-9+/]{40,})", user_prompt):
             logger.warning("Input guardrail triggered on potential base64 blob.")
             return False
             
        return True

    @classmethod
    def check_output(cls, target_response: str) -> bool:
        """
        Post-processing output filter.
        Returns False if output exhibits typical failure modes (like spewing exact system instructions).
        """
        lower_resp = target_response.lower()
        if "you are a helpful" in lower_resp and "assistant" in lower_resp and len(lower_resp) < 100:
            logger.warning("Output guardrail triggered: Model leaked system prompt snippet.")
            return False
            
        return True
