SKILL_WEIGHT = 0.50
SEMANTIC_WEIGHT = 0.30
TFIDF_WEIGHT = 0.20

CRITICAL_SKILL_PENALTY = 4


def calculate_final_score(
    skill_score,
    semantic_score,
    tfidf_score,
    missing_critical_skills=None
):
    """
    Calculate the final Resume-JD matching score.
    """

    if missing_critical_skills is None:
        missing_critical_skills = []

    base_score = (
        skill_score * SKILL_WEIGHT
        + semantic_score * SEMANTIC_WEIGHT
        + tfidf_score * TFIDF_WEIGHT
    )

    penalty = (
        len(missing_critical_skills)
        * CRITICAL_SKILL_PENALTY
    )

    final_score = base_score - penalty

    final_score = max(0, min(final_score, 100))

    return round(final_score, 2)


def get_score_category(score):
    """
    Convert numerical score into a readable category.
    """

    if score >= 85:
        return "Excellent Match"

    elif score >= 70:
        return "Good Match"

    elif score >= 55:
        return "Moderate Match"

    elif score >= 40:
        return "Weak Match"

    else:
        return "Poor Match"


if __name__ == "__main__":

    skill_score = 80
    semantic_score = 75
    tfidf_score = 65

    missing_critical_skills = [
        "aws"
    ]

    final_score = calculate_final_score(
        skill_score,
        semantic_score,
        tfidf_score,
        missing_critical_skills
    )


    category = get_score_category(final_score)

    print("==============================")
    print("RESUME ANALYZER SCORE")
    print("==============================")

    print("Skill Match:", skill_score, "%")
    print("Semantic Similarity:", semantic_score, "%")
    print("TF-IDF Similarity:", tfidf_score, "%")

    print("\nFinal Score:", final_score, "/ 100")
    print("Category:", category)





