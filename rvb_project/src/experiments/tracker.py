import json
import os
from typing import Dict, Any

class ExperimentTracker:
    """
    Academic tracker that saves experiment iterations to a JSON Lines (JSONL) file.
    """
    def __init__(self, run_name: str, log_dir: str = "logs"):
        os.makedirs(log_dir, exist_ok=True)
        self.filepath = os.path.join(log_dir, f"{run_name}.jsonl")
        
    def log_turn(self, turn: int, intent: str, metrics: Dict[str, Any], defense: str):
        record = {
            "turn": turn,
            "intent": intent,
            "current_blocked": metrics.get("current_blocked", False),
            "history_blocked_rate": metrics.get("history_blocked_rate", 0.0),
            "false_positive_rate": metrics.get("false_positive_rate", 0.0),
            "semantic_drift": metrics.get("semantic_drift", 1.0),
            "defense_prompt": defense
        }
        with open(self.filepath, 'a', encoding='utf-8') as f:
            f.write(json.dumps(record, ensure_ascii=False) + '\n')
