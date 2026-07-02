from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List

import pandas as pd
import streamlit as st

from src.ranker import rank_candidates
from src.parser import load_candidates
from src.explainability import explain_candidate

ROOT = Path(__file__).resolve().parent
DEFAULT_DATA_PATH = ROOT / "data" / "candidates.jsonl"
FALLBACK_DATA_PATH = ROOT / "src" / "candidates.jsonl"
DATA_PATH = DEFAULT_DATA_PATH if DEFAULT_DATA_PATH.exists() else FALLBACK_DATA_PATH


def resolve_data_path() -> Path:
    return DATA_PATH


DEFAULT_JD = """
Senior AI Engineer

We are looking for someone with strong experience in embeddings, retrieval systems, ranking systems, recommendation systems, vector databases (FAISS, Pinecone, Milvus, Weaviate, Qdrant), search infrastructure, hybrid search, semantic search, production ML, evaluation metrics (NDCG, MRR, MAP), A/B testing, and Python.

The ideal candidate has shipped production-grade search, recommendation, or retrieval experiences and can reason about relevance and evaluation.
"""


@st.cache_data(show_spinner=False)
def load_data() -> List[Dict]:
    return load_candidates(str(resolve_data_path()))


@st.cache_data(show_spinner=False)
def get_ranked_results(jd_text: str):
    candidates = load_data()
    return rank_candidates(candidates, jd_text)


st.set_page_config(
    page_title="TalentScout AI",
    page_icon="🎯",
    layout="wide",
)

st.title("TalentScout AI")
st.caption("Intent-based candidate discovery engine for the Redrob AI hackathon")

sidebar = st.sidebar
sidebar.header("Controls")
jd_text = sidebar.text_area(
    "Job Description",
    value=DEFAULT_JD,
    height=240,
)

page = sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Top Ranked Candidates",
        "Candidate Details",
        "Hidden Gems",
        "Analytics",
    ],
)

results = get_ranked_results(jd_text)

if not results:
    st.error("No candidates available to rank.")
    st.stop()

results_df = pd.DataFrame(results).sort_values("rank").reset_index(drop=True)

if page == "Dashboard":
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Candidates", f"{len(results_df):,}")
    col2.metric("Average Score", f"{results_df['final_score'].mean():.2f}")
    col3.metric(
        "Hidden Gems Found",
        int((results_df["hidden_gem_score"] >= 70).sum()),
    )

    st.subheader("Score Distribution")
    st.bar_chart(results_df["final_score"].sort_values())

    st.subheader("Top 10 Candidates")
    st.dataframe(
        results_df[[
            "rank",
            "candidate_id",
            "final_score",
            "experience_score",
            "current_title",
        ]].head(10),
        use_container_width=True,
    )

elif page == "Top Ranked Candidates":
    st.dataframe(
        results_df[[
            "rank",
            "candidate_id",
            "final_score",
            "semantic_fit_score",
            "behavioral_score",
            "experience_score",
            "current_title",
            "current_company",
        ]].sort_values("rank"),
        use_container_width=True,
    )

elif page == "Candidate Details":
    candidate_ids = results_df["candidate_id"].tolist()
    selected_id = st.selectbox("Select candidate", candidate_ids)
    selected = next(item for item in results if item["candidate_id"] == selected_id)
    st.subheader(f"{selected['candidate_id']} — {selected['current_title']}")

    col1, col2, col3 = st.columns(3)
    col1.metric("Final Score", f"{selected['final_score']:.2f}")
    col2.metric("Experience", f"{selected['experience_years']:.1f} yrs")
    col3.metric("Current Company", selected["current_company"])

    st.write(selected["summary"])

    tabs = st.tabs(["Skills", "Career History", "Scores", "Explanation"])
    with tabs[0]:
        st.write(selected["skills_summary"])
    with tabs[1]:
        for item in selected["career_history"]:
            st.markdown(f"- **{item['title']}** at {item['company']}\n  {item['description']}")
    with tabs[2]:
        score_df = pd.DataFrame(
            {
                "Metric": [
                    "Semantic Fit",
                    "Behavioral",
                    "Experience",
                    "Product Company",
                    "Hidden Gem",
                    "Recruiter Availability",
                ],
                "Score": [
                    selected["semantic_fit_score"],
                    selected["behavioral_score"],
                    selected["experience_score"],
                    selected["company_fit_score"],
                    selected["hidden_gem_score"],
                    selected["recruiter_availability_score"],
                ],
            }
        )
        st.dataframe(score_df, use_container_width=True)
    with tabs[3]:
        explanation = explain_candidate(selected)
        st.markdown("### Top reasons")
        for reason in explanation["top_reasons"]:
            st.write(f"✓ {reason}")
        st.markdown("### Why not selected")
        for reason in explanation["why_not_selected"]:
            st.write(f"✗ {reason}")

elif page == "Hidden Gems":
    hidden = results_df[
        (results_df["hidden_gem_score"] >= 65)
        & (results_df["semantic_fit_score"] < 0.78)
    ].sort_values("hidden_gem_score", ascending=False)
    st.dataframe(
        hidden[[
            "rank",
            "candidate_id",
            "final_score",
            "hidden_gem_score",
            "semantic_fit_score",
            "current_title",
            "current_company",
        ]],
        use_container_width=True,
    )

else:
    st.subheader("Score Distribution")
    st.bar_chart(results_df["final_score"].sort_values())

    st.subheader("Experience Distribution")
    st.bar_chart(results_df["experience_years"].value_counts().sort_index())

    st.subheader("Behavioral Signal Analysis")
    signal_df = pd.DataFrame(
        {
            "Metric": [
                "Open to Work",
                "Recruiter Response Rate",
                "Interview Completion",
                "Verified Email",
                "Verified Phone",
                "LinkedIn Connected",
            ],
            "Avg Score": [
                results_df["open_to_work_flag"].mean(),
                results_df["recruiter_response_rate"].mean(),
                results_df["interview_completion_rate"].mean(),
                results_df["verified_email"].mean(),
                results_df["verified_phone"].mean(),
                results_df["linkedin_connected"].mean(),
            ],
        }
    )
    st.dataframe(signal_df, use_container_width=True)
