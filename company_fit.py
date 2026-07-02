from __future__ import annotations

from typing import Any, Dict

PRODUCT_COMPANY_HINTS = {
    "startup",
    "saas",
    "product",
    "marketplace",
    "platform",
    "ai",
    "ml",
    "search",
    "recommendation",
}

SERVICE_COMPANY_HINTS = {
    "infosys",
    "tcs",
    "wipro",
    "mindtree",
    "cognizant",
    "capgemini",
    "accenture",
    "deloitte",
    "hcl",
    "techmahindra",
}


def company_fit_score(candidate: Dict[str, Any]) -> float:
    """Reward product-led careers and penalize service-company-heavy backgrounds."""
    profile = candidate.get("profile", {})
    career_history = candidate.get("career_history", [])

    text = " ".join(
        [
            profile.get("current_company", ""),
            profile.get("current_industry", ""),
            profile.get("headline", ""),
            profile.get("summary", ""),
            *[item.get("company", "") for item in career_history],
            *[item.get("industry", "") for item in career_history],
        ]
    ).lower()

    score = 50.0

    if any(hint in text for hint in PRODUCT_COMPANY_HINTS):
        score += 25
    if any(hint in text for hint in SERVICE_COMPANY_HINTS):
        score -= 25

    return max(0.0, min(100.0, score))
