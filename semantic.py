from __future__ import annotations

from typing import Iterable, List

import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer

MODEL_NAME = "BAAI/bge-small-en-v1.5"
_model = None


def load_model() -> SentenceTransformer:
    global _model
    if _model is None:
        _model = SentenceTransformer(MODEL_NAME)
    return _model


def semantic_fit_score(jd_text: str, candidate_text: str) -> float:
    """Compute semantic similarity between JD and candidate text."""
    try:
        model = load_model()
        jd_embedding = model.encode([jd_text], normalize_embeddings=True)
        candidate_embedding = model.encode([candidate_text], normalize_embeddings=True)
        score = cosine_similarity(jd_embedding, candidate_embedding)[0][0]
        return float(np.clip(score, 0.0, 1.0))
    except Exception:
        return 0.0


def batch_semantic_fit_scores(jd_text: str, candidate_texts: Iterable[str]) -> List[float]:
    """Batch-compute semantic scores for many candidate documents."""
    texts = list(candidate_texts)
    if not texts:
        return []

    try:
        model = load_model()
        jd_embedding = model.encode([jd_text], normalize_embeddings=True)
        candidate_embeddings = model.encode(texts, normalize_embeddings=True)
        scores = cosine_similarity(jd_embedding, candidate_embeddings)[0]
        return [float(np.clip(score, 0.0, 1.0)) for score in scores]
    except Exception:
        return [0.0] * len(texts)


def semantic_score(jd_text: str, candidate_text: str) -> float:
    """Backward-compatible alias for semantic_fit_score."""
    return semantic_fit_score(jd_text, candidate_text)
