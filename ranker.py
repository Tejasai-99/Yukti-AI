from __future__ import annotations

import logging
from typing import Any, Dict, List

import numpy as np
import pandas as pd
from tqdm import tqdm

from src.behavioral import behavioral_score
from src.company_fit import company_fit_score
from src.experience import experience_score
from src.hidden_gems import hidden_gem_score
from src.parser import candidate_text, format_skills
from src.semantic import batch_semantic_fit_scores

logger = logging.getLogger(__name__)


def normalize_score(value: float) -> float:
    return float(np.clip(value, 0.0, 100.0))


def recruiter_availability_score(candidate: Dict[str, Any]) -> float:
    """Score recruiter availability using activity and flexibility signals."""
    signals = candidate.get("redrob_signals", {})
    score = 0.0

    if signals.get("open_to_work_flag", False):
        score += 35
    if signals.get("willing_to_relocate", False):
        score += 25
    score += min(25, float(signals.get("search_appearance_30d", 0)) * 0.5)
    score += min(15, float(signals.get("saved_by_recruiters_30d", 0)) * 3)

    return normalize_score(score)


def rank_candidates(candidates: List[Dict[str, Any]], jd_text: str) -> List[Dict[str, Any]]:
    """Rank candidates using a weighted model and return a detailed result set."""
    candidates = candidates[:1000]
    docs = [candidate_text(candidate) for candidate in candidates]
    semantic_scores = batch_semantic_fit_scores(jd_text, docs)

    ranked: List[Dict[str, Any]] = []

    for candidate, semantic_fit in tqdm(
        zip(candidates, semantic_scores),
        total=len(candidates),
        desc="Ranking candidates",
        unit="candidate",
    ):
        try:
            profile = candidate.get("profile", {})
            signals = candidate.get("redrob_signals", {})

            behavior = behavioral_score(candidate)
            exp = experience_score(candidate)
            company_fit = company_fit_score(candidate)
            hidden_gem = hidden_gem_score(candidate)
            recruiter_availability = recruiter_availability_score(candidate)

            final_score = (
                0.45 * semantic_fit
                + 0.15 * behavior
                + 0.15 * exp
                + 0.10 * company_fit
                + 0.10 * hidden_gem
                + 0.05 * recruiter_availability
            )

            detailed = {
                "candidate_id": candidate.get("candidate_id", ""),
                "rank": 0,
                "final_score": float(final_score),
                "semantic_fit_score": float(semantic_fit),
                "behavioral_score": float(behavior),
                "experience_score": float(exp),
                "company_fit_score": float(company_fit),
                "hidden_gem_score": float(hidden_gem),
                "recruiter_availability_score": float(recruiter_availability),
                "experience_years": float(profile.get("years_of_experience", 0.0)),
                "current_title": profile.get("current_title", ""),
                "current_company": profile.get("current_company", ""),
                "summary": profile.get("summary", ""),
                "skills_summary": format_skills(candidate),
                "career_history": candidate.get("career_history", []),
                "open_to_work_flag": bool(signals.get("open_to_work_flag", False)),
                "recruiter_response_rate": float(signals.get("recruiter_response_rate", 0.0)),
                "interview_completion_rate": float(signals.get("interview_completion_rate", 0.0)),
                "verified_email": bool(signals.get("verified_email", False)),
                "verified_phone": bool(signals.get("verified_phone", False)),
                "linkedin_connected": bool(signals.get("linkedin_connected", False)),
            }
            ranked.append(detailed)
        except Exception as exc:
            logger.warning("Skipping candidate %s due to error: %s", candidate.get("candidate_id", "unknown"), exc)

    ranked.sort(key=lambda item: item["final_score"], reverse=True)
    for index, item in enumerate(ranked, start=1):
        item["rank"] = index

    return ranked


def save_ranked_candidates(results: List[Dict[str, Any]], output_path: str) -> None:
    """Persist ranking output to CSV."""
    df = pd.DataFrame(results)
    df[["rank", "candidate_id", "final_score"]].to_csv(output_path, index=False)
