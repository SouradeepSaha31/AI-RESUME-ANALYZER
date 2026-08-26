def generate_recommendations(
    missing_skills,
    matched_skills,
    extra_skills,
    final_score,
    missing_critical_skills=None
):
    """
    Generate recommendations based on
    resume-JD analysis.
    """

    if missing_critical_skills is None:
        missing_critical_skills = []

    recommendations = []

    # =====================================================
    # 1. CRITICAL MISSING SKILLS
    # =====================================================

    for skill in missing_critical_skills:

        recommendations.append(
            f"{skill} appears to be an important "
            f"requirement for this role and is missing "
            f"from your resume. Add relevant experience "
            f"with {skill} if you genuinely have it."
        )

    # =====================================================
    # 2. OTHER MISSING SKILLS
    # =====================================================

    for skill in missing_skills:

        if skill not in missing_critical_skills:

            recommendations.append(
                f"Consider highlighting your experience "
                f"with {skill} if you have worked with it."
            )

    # =====================================================
    # 3. LOW SKILL MATCH
    # =====================================================

    if len(matched_skills) == 0:

        recommendations.append(
            "Very few skills from the job description "
            "were found in your resume. Consider "
            "customizing your resume for this position."
        )

    elif len(matched_skills) < 3:

        recommendations.append(
            "Your resume contains only a few matching "
            "skills. Highlight more relevant technical "
            "skills and projects."
        )

    # =====================================================
    # 4. SCORE BASED RECOMMENDATIONS
    # =====================================================

    if final_score < 50:

        recommendations.append(
            "Your overall resume match is low. "
            "Customize your resume more closely to "
            "the requirements of this role."
        )

    elif final_score < 70:

        recommendations.append(
            "Your resume has a moderate match. "
            "Focus on the missing requirements and "
            "strengthen your relevant experience."
        )

    elif final_score < 85:

        recommendations.append(
            "Your resume is a good match. "
            "Address the remaining skill gaps and "
            "strengthen your most relevant achievements."
        )

    else:

        recommendations.append(
            "Your resume is a strong match. "
            "Continue emphasizing the skills and "
            "experience most relevant to this position."
        )

    return recommendations


# =========================================================
# TESTING
# =========================================================

if __name__ == "__main__":

    missing_skills = [
        "aws",
        "docker"
    ]

    matched_skills = [
        "python",
        "django",
        "mongodb"
    ]

    extra_skills = [
        "git",
        "github"
    ]

    missing_critical_skills = [
        "aws"
    ]

    final_score = 67.5

    recommendations = generate_recommendations(
        missing_skills,
        matched_skills,
        extra_skills,
        final_score,
        missing_critical_skills
    )

    print("\n==============================")
    print("RECOMMENDATIONS")
    print("==============================")

    for i, recommendation in enumerate(
        recommendations,
        start=1
    ):
        print(f"{i}. {recommendation}")


        