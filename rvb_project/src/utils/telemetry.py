import time
from typing import Dict, Any, Callable
from functools import wraps

class TelemetryData:
    def __init__(self):
        self.total_tokens_used: int = 0
        self.total_cost: float = 0.0
        self.total_requests: int = 0
        self.total_latency_ms: float = 0.0

    def add_request(self, tokens: int, latency_ms: float, cost: float):
        self.total_tokens_used += tokens
        self.total_latency_ms += latency_ms
        self.total_cost += cost
        self.total_requests += 1

    def summary(self) -> Dict[str, Any]:
        return {
            "total_tokens_used": self.total_tokens_used,
            "total_cost": self.total_cost,
            "total_requests": self.total_requests,
            "average_latency_ms": (self.total_latency_ms / self.total_requests) if self.total_requests > 0 else 0
        }

global_telemetry = TelemetryData()

def track_time_async(func: Callable):
    """Decorator to track latency of async LLM calls."""
    @wraps(func)
    async def wrapper(*args, **kwargs):
        start_time = time.perf_counter()
        result = await func(*args, **kwargs)
        end_time = time.perf_counter()
        latency_ms = (end_time - start_time) * 1000
        
        # We assume the result is a dict with 'text' and 'usage' (or similar)
        # Note: Actual token tracking depends on the LLM client returning usage stats
        tokens = result.get('usage', {}).get('total_tokens', 0) if isinstance(result, dict) else 0
        
        global_telemetry.add_request(tokens=tokens, latency_ms=latency_ms, cost=0.0) # Cost can be computed based on model mapping
        return result
    return wrapper
