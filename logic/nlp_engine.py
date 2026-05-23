import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from data.skills import get_skill_terms


def clean_text(text):
    """
    Make raw text easier for NLP processing.
    """
    if not text:
        return ""

    text = text.lower()
    text = text.replace("\n", " ")
    text = re.sub(r"[^a-z0-9+#. ]", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def calculate_similarity(resume_text, job_text):
    """
    Compare resume text and job description text using TF-IDF + cosine similarity.
    """
    resume_text = clean_text(resume_text)
    job_text = clean_text(job_text)

    if not resume_text or not job_text:
        return 0

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2),
        max_features=3000
    )

    try:
        vectors = vectorizer.fit_transform([resume_text, job_text])
        score = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]

        return round(score * 100, 2)

    except ValueError:
        return 0


def skill_found(text, skill_terms):
    """
    Check if any version of a skill exists in the text.
    Example: aws can match aws or amazon web services.
    """
    for term in skill_terms:
        clean_term = clean_text(term)

        if not clean_term:
            continue

        pattern = r"(?<![a-z0-9+#.])" + re.escape(clean_term) + r"(?![a-z0-9+#.])"

        if re.search(pattern, text):
            return True

    return False


def extract_skills(text):
    """
    Extract skills from resume or job description using the skill dataset.
    """
    text = clean_text(text)
    skill_terms = get_skill_terms()

    found_skills = []

    for main_skill, terms in skill_terms.items():
        if skill_found(text, terms):
            found_skills.append(main_skill)

    return sorted(list(set(found_skills)))


def compare_skills(resume_text, job_text):
    """
    Find resume skills, job skills, matched skills, and missing skills.
    """
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_text)

    matched_skills = sorted(list(set(resume_skills) & set(job_skills)))
    missing_skills = sorted(list(set(job_skills) - set(resume_skills)))

    return {
        "resume_skills": resume_skills,
        "job_skills": job_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }


def calculate_skill_score(matched_skills, job_skills):
    """
    Calculate how many required job skills were found in the resume.
    """
    if not job_skills:
        return 0

    score = (len(matched_skills) / len(job_skills)) * 100

    return round(score, 2)


def get_top_keywords(job_text, total_keywords=15):
    """
    Find important keywords from the job description using TF-IDF.
    """
    job_text = clean_text(job_text)

    if not job_text:
        return []

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2),
        max_features=1000
    )

    try:
        vector = vectorizer.fit_transform([job_text])

        words = vectorizer.get_feature_names_out()
        scores = vector.toarray()[0]

        keyword_scores = list(zip(words, scores))
        keyword_scores = sorted(keyword_scores, key=lambda item: item[1], reverse=True)

        keywords = []

        for word, score in keyword_scores[:total_keywords]:
            keywords.append(word)

        return keywords

    except ValueError:
        return []