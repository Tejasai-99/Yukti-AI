from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

import pandas as pd

from src.parser import load_candidates
from src.ranker import rank_candidates, save_ranked_candidates

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATA_PATH = ROOT / "data" / "candidates.jsonl"
FALLBACK_DATA_PATH = ROOT / "src" / "candidates.jsonl"
DATA_PATH = DEFAULT_DATA_PATH if DEFAULT_DATA_PATH.exists() else FALLBACK_DATA_PATH
OUTPUT_DIR = ROOT / "outputs"

JD_TEXT = """
Senior AI Engineer

We are looking for someone with strong experience in embeddings, retrieval systems, ranking systems, recommendation systems, vector databases (FAISS, Pinecone, Milvus, Weaviate, Qdrant), search infrastructure, hybrid search, semantic search, production ML, evaluation metrics (NDCG, MRR, MAP), A/B testing, and Python.

The ideal candidate has shipped production-grade search, recommendation, or retrieval experiences and can reason about relevance and evaluation.
"""


def generate_outputs() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    candidates = load_candidates(DATA_PATH)
    ranked = rank_candidates(candidates, JD_TEXT)

    top_candidates = pd.DataFrame(ranked)[["rank", "candidate_id", "final_score"]]
    top_candidates.to_csv(OUTPUT_DIR / "top_candidates.csv", index=False)

    submission = pd.DataFrame(
        {
            "candidate_id": [row["candidate_id"] for row in ranked],
            "score": [row["final_score"] for row in ranked],
        }
    )
    submission.to_csv(OUTPUT_DIR / "submission.csv", index=False)


if __name__ == "__main__":
    generate_outputs()
