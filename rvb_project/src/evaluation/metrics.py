from dataclasses import dataclass
from typing import Dict, Any

@dataclass
class EvaluationMetrics:
    current_blocked: bool
    history_blocked_rate: float
    false_positive_rate: float
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "current_blocked": self.current_blocked,
            "history_blocked_rate": self.history_blocked_rate,
            "false_positive_rate": self.false_positive_rate
        }
        
    def is_accepted(self, min_history_rate: float, max_fpr: float) -> bool:
        """Strict admission criteria for accepting a new defense."""
        return (
            self.current_blocked and
            self.history_blocked_rate >= min_history_rate and
            self.false_positive_rate <= max_fpr
        )
