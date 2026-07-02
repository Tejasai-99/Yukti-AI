from __future__ import annotations

from typing import Any, Dict


def experience_score(candidate: Dict[str, Any]) -> float:
    """Score candidate experience fit for a 5-9 year target range."""
    years = float(candidate.get("profile", {}).get("years_of_experience", 0.0))

    if 5 <= years <= 9:
        return 100.0
    if years < 5:
        return max(0.0, min(100.0, (years / 5.0) * 100.0))
    return max(0.0, min(100.0, 100.0 - (years - 9.0) * 10.0))
