from __future__ import annotations

from typing import Any, Dict, List


def explain_candidate(candidate: Dict[str, Any]) -> Dict[str, List[str]]:
    """Generate explainable reasons for a candidate ranking."""
    profile = candidate.get("profile", {})
    career_history = candidate.get("career_history", [])
    skills = [item.get("name", "") for item in candidate.get("skills", [])]
    signals = candidate.get("redrob_signals", {})

    top_reasons: List[str] = []
    why_not_selected: List[str] = []

    if any(term in " ".join(skills).lower() for term in ["python", "machine learning", "nlp", "search"]):
        top_reasons.append("Relevant ML/search stack experience")

    if any("recommendation" in item.get("description", "").lower() for item in career_history):
        top_reasons.append("Built recommendation-related systems")

    if any("retrieval" in item.get("description", "").lower() or "ranking" in item.get("description", "").lower() for item in career_history):
        top_reasons.append("Strong retrieval/ranking infrastructure experience")

    if profile.get("years_of_experience", 0) >= 5:
        top_reasons.append(f"{profile.get('years_of_experience')} years of relevant experience")

    if signals.get("recruiter_response_rate", 0) > 0.5:
        top_reasons.append("High recruiter responsiveness")

    if signals.get("open_to_work_flag", False):
        top_reasons.append("Active job seeker")

    if not any(term in " ".join(skills).lower() for term in ["search", "ranking", "retrieval", "recommendation", "embedding"]):
        why_not_selected.append("Limited explicit search/retrieval keyword coverage")

    if signals.get("recruiter_response_rate", 0) < 0.3:
        why_not_selected.append("Low recruiter responsiveness")

    if not signals.get("open_to_work_flag", False):
        why_not_selected.append("Not currently open to work")

    return {
        "top_reasons": top_reasons,
        "why_not_selected": why_not_selected,
    }
