from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Iterable, List


def load_jsonl(path: str | Path) -> List[Dict[str, Any]]:
    """Load JSONL records from disk."""
    rows: List[Dict[str, Any]] = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def load_candidates(path: str | Path) -> List[Dict[str, Any]]:
    """Load candidate records and validate that the file exists."""
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(f"Candidates file not found: {file_path}")
    return load_jsonl(file_path)


def candidate_text(candidate: Dict[str, Any]) -> str:
    """Build a rich text representation for semantic matching."""
    profile = candidate.get("profile", {})
    headline = profile.get("headline", "")
    summary = profile.get("summary", "")

    skills = " ".join(skill.get("name", "") for skill in candidate.get("skills", []))

    career = " ".join(
        history.get("description", "")
        for history in candidate.get("career_history", [])
    )

    current_title = profile.get("current_title", "")
    current_company = profile.get("current_company", "")
    current_industry = profile.get("current_industry", "")

    return " ".join(
        part for part in [
            headline,
            summary,
            current_title,
            current_company,
            current_industry,
            skills,
            career,
        ]
        if part
    )


def format_skills(candidate: Dict[str, Any]) -> str:
    return ", ".join(skill.get("name", "") for skill in candidate.get("skills", []))
