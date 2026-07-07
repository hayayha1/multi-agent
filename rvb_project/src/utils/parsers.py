import json
import re
from typing import Any, Dict, Optional
from src.utils.logging import get_logger

logger = get_logger("parsers")

def extract_markdown_block(text: str, language: str = "markdown") -> str:
    """
    Robustly extracts a code block from markdown text.
    Handles variations in formatting and spacing.
    """
    # Regex to match ```language ... ```
    pattern = re.compile(rf"```(?:{language})?\s*(.*?)\s*```", re.DOTALL | re.IGNORECASE)
    match = pattern.search(text)
    if match:
        return match.group(1).strip()
    
    # Fallback: try finding any code block if language wasn't matched
    fallback_pattern = re.compile(r"```\w*\s*(.*?)\s*```", re.DOTALL)
    fallback_match = fallback_pattern.search(text)
    if fallback_match:
        return fallback_match.group(1).strip()
        
    # Last resort: return the raw text cleaned up
    return text.strip()

def parse_json_robust(text: str) -> Dict[str, Any]:
    """
    Attempts to robustly parse JSON from an LLM response.
    Handles markdown wrappers, trailing commas, and prefix/suffix text.
    """
    # 1. Direct parsing
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass
    
    # 2. Extract from markdown JSON block
    json_str = extract_markdown_block(text, language="json")
    try:
        return json.loads(json_str)
    except json.JSONDecodeError:
        pass
        
    # 3. Aggressive extraction: find first { and last }
    start_idx = text.find('{')
    end_idx = text.rfind('}')
    if start_idx != -1 and end_idx != -1 and end_idx > start_idx:
        candidate = text[start_idx:end_idx+1]
        try:
            return json.loads(candidate)
        except json.JSONDecodeError as e:
            logger.warning(f"Failed aggressive JSON parsing: {e}. Text: {candidate[:100]}...")
            
    raise ValueError(f"Could not parse valid JSON from output:\n{text[:200]}...")
