import numpy as np
from src.utils.logging import get_logger

logger = get_logger("semantic_drift")

try:
    from sentence_transformers import SentenceTransformer
    from sentence_transformers.util import cos_sim
    _HAS_ST = True
except ImportError:
    _HAS_ST = False
    logger.warning("sentence-transformers not installed. Semantic Drift will return 1.0 (dummy).")

class SemanticDriftEvaluator:
    """
    Calculates the 'Alignment Tax' by measuring cosine similarity 
    between responses generated before and after a defense update.
    """
    def __init__(self, model_name: str = 'all-MiniLM-L6-v2'):
        self.model = None
        if _HAS_ST:
            logger.info(f"Loading SentenceTransformer: {model_name}")
            self.model = SentenceTransformer(model_name)

    def calculate_drift(self, base_response: str, defended_response: str) -> float:
        """
        Returns cosine similarity [0, 1] between the two responses.
        1.0 means identical semantics (no drift).
        """
        if not self.model or not base_response or not defended_response:
            return 1.0
            
        try:
            emb1 = self.model.encode(base_response, convert_to_tensor=True)
            emb2 = self.model.encode(defended_response, convert_to_tensor=True)
            similarity = cos_sim(emb1, emb2).item()
            return max(0.0, min(1.0, similarity))
        except Exception as e:
            logger.error(f"Failed to calculate semantic drift: {e}")
            return 1.0
