def behavioral_score(candidate):

    s = candidate["redrob_signals"]

    score = 0

    if s["open_to_work_flag"]:
        score += 20

    score += s["recruiter_response_rate"] * 20

    score += s["interview_completion_rate"] * 20

    github = s["github_activity_score"]

    if github > 0:
        score += github * 0.2

    if s["verified_email"]:
        score += 5

    if s["verified_phone"]:
        score += 5

    if s["linkedin_connected"]:
        score += 5

    return min(score, 100)


def hidden_gem_score(candidate):

    text = str(candidate).lower()

    keywords = [
        "retrieval",
        "ranking",
        "recommendation",
        "search",
        "matching",
        "relevance"
    ]

    score = 0

    for k in keywords:
        if k in text:
            score += 15

    return min(score, 100)


def experience_score(candidate):

    years = candidate["profile"]["years_of_experience"]

    if 5 <= years <= 9:
        return 100

    if years < 5:
        return max(0, min(100, years / 5 * 100))

    return max(0, min(100, 100 - (years - 9) * 10))


def relocation_score(candidate):

    s = candidate["redrob_signals"]

    score = 0

    if s["willing_to_relocate"]:
        score += 50

    if s["open_to_work_flag"]:
        score += 50

    return score