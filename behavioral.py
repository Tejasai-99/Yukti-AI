from __future__ import annotations

from typing import Any, Dict


def behavioral_score(candidate: Dict[str, Any]) -> float:
    """Score candidate activity and recruiter engagement signals."""
    signals = candidate.get("redrob_signals", {})

    score = 0.0

    if signals.get("open_to_work_flag", False):
        score += 20

    score += float(signals.get("recruiter_response_rate", 0.0)) * 20
    score += float(signals.get("interview_completion_rate", 0.0)) * 20

    github = float(signals.get("github_activity_score", 0.0))
    if github > 0:
        score += github * 0.2

    if signals.get("verified_email", False):
        score += 5
    if signals.get("verified_phone", False):
        score += 5
    if signals.get("linkedin_connected", False):
        score += 5

    return max(0.0, min(100.0, score))
