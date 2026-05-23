def get_match_level(score):
    if score >= 80:
        return "Excellent Match"

    if score >= 65:
        return "Good Match"

    if score >= 50:
        return "Average Match"

    return "Needs Improvement"


def get_score_message(score):
    if score >= 80:
        return "Your resume is strongly aligned with this job."

    if score >= 65:
        return "Your resume matches the job fairly well, but there is still room to improve."

    if score >= 50:
        return "Your resume has some relevant parts, but it needs better alignment."

    return "Your resume does not match this job strongly yet."


def get_recommendations(final_score, missing_skills, top_keywords):
    suggestions = []

    if final_score < 50:
        suggestions.append("Add more job-related skills and keywords from the job description.")
        suggestions.append("Improve your project section with tools, technologies, and outcomes.")
        suggestions.append("Use clear technical words that match the role you are applying for.")

    elif final_score < 70:
        suggestions.append("Your resume is close, but you should improve technical alignment.")
        suggestions.append("Add missing skills if you actually know them.")
        suggestions.append("Rewrite your project and experience points using stronger action verbs.")

    else:
        suggestions.append("Your resume is already a good match for this job.")
        suggestions.append("Make your strongest projects more visible near the top.")
        suggestions.append("Add GitHub, live demo, or deployment links if available.")

    if missing_skills:
        important_missing = missing_skills[:6]
        suggestions.append(
            "Important missing skills to focus on: " + ", ".join(important_missing)
        )

    if top_keywords:
        useful_keywords = top_keywords[:6]
        suggestions.append(
            "Useful job keywords you can naturally include: " + ", ".join(useful_keywords)
        )

    return suggestions


def calculate_final_score(similarity_score, skill_score, similarity_weight, skill_weight):
    final_score = (similarity_score * similarity_weight) + (skill_score * skill_weight)
    return round(final_score, 2)