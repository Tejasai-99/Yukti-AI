from __future__ import annotations

from typing import Any, Dict

HIDDEN_GEM_KEYWORDS = [
    "retrieval",
    "ranking",
    "recommendation",
    "matching",
    "search systems",
    "search infrastructure",
    "hybrid search",
    "semantic search",
    "recommendation engine",
    "production ml",
    "evaluation metrics",
]


def hidden_gem_score(candidate: Dict[str, Any]) -> float:
    """Detect strong production search/retrieval signals that may be buried in text."""
    text = str(candidate).lower()

    score = 0.0
    for keyword in HIDDEN_GEM_KEYWORDS:
        if keyword in text:
            score += 12

    # Extra reward for evidence beyond raw buzzwords
    if any(term in text for term in ["production", "shipped", "launched", "metrics", "experimentation"]):
        score += 10

    return max(0.0, min(100.0, score))
