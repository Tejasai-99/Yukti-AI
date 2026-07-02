# TalentScout AI

TalentScout AI is an intent-based candidate discovery engine designed for the Redrob AI hackathon. The platform ranks candidates for a target job description by combining semantic relevance, behavioral signals, experience fit, product-company alignment, and hidden-gem detection.

## Problem Statement

Recruiters often struggle to identify candidates who are genuinely aligned with the role beyond keyword overlap. TalentScout AI addresses this by:

- understanding semantic intent from the job description,
- scoring production evidence and recruiter signals,
- rewarding candidates with relevant search/recommendation/retrieval experience,
- surfacing hidden gems that may not explicitly mention every buzzword.

## Architecture Diagram

```text
Job Description
      |
      v
+--------------------------+
|      Semantic Layer       |
|  JD text + candidate text |
+--------------------------+
      |
      v
+--------------------------+
| Feature Scoring Engine    |
| - semantic fit           |
| - behavioral             |
| - experience             |
| - company fit            |
| - hidden gems            |
| - recruiter availability |
+--------------------------+
      |
      v
+--------------------------+
| Ranking + Explainability |
| final score + reasons    |
+--------------------------+
      |
      v
+--------------------------+
| Streamlit Dashboard       |
| analytics + candidate UI |
+--------------------------+
```

## Scoring Formula

The final score is computed as:

- 45% Semantic Fit
- 15% Behavioral Score
- 15% Experience Score
- 10% Product Company Fit
- 10% Hidden Gem Score
- 5% Recruiter Availability Score

## Feature Engineering

- Candidate text is built from headline, summary, skills, and career descriptions.
- Semantic similarity is calculated using the BAAI/bge-small-en-v1.5 encoder.
- Behavioral signals include recruiter response rate, interview completion, activity, and verification signals.
- Product-company fit uses a curated list of startup/product-like companies and penalizes service-heavy employers.
- Hidden-gem detection looks for production search/retrieval/recommendation patterns, even when the keyword density is low.

## Behavioral Signals

The behavioral score uses:

- `open_to_work_flag`
- `recruiter_response_rate`
- `interview_completion_rate`
- `github_activity_score`
- `verified_email`
- `verified_phone`
- `linkedin_connected`

## Hidden Gem Discovery

The system rewards candidates who demonstrate:

- search systems
- retrieval systems
- recommendation engines
- ranking systems
- matching systems

even if they do not explicitly mention every JD keyword.

## Installation

```bash
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
```

## Usage

```bash
streamlit run app.py
```

You can also run the ranking script directly to generate the CSV outputs:

```bash
python -c "from src.submission import generate_outputs; generate_outputs()"
```

## Screenshots

Add screenshots of the dashboard, candidate details view, and analytics section here for presentation.
