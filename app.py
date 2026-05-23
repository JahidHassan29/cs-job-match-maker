import streamlit as st

from config import APP_TITLE, APP_ICON, SIMILARITY_WEIGHT, SKILL_WEIGHT

from logic.file_reader import get_resume_text
from logic.nlp_engine import (
    calculate_similarity,
    compare_skills,
    calculate_skill_score,
    get_top_keywords
)
from logic.recommendation import (
    get_match_level,
    get_score_message,
    get_recommendations,
    calculate_final_score
)

from ui.style import load_custom_css
from ui.components import (
    show_hero,
    show_section_header,
    show_score_card,
    show_match_summary,
    show_badges,
    show_suggestion,
    show_empty_message
)


st.set_page_config(
    page_title=APP_TITLE,
    page_icon=APP_ICON,
    layout="wide"
)

load_custom_css()
show_hero()


left_col, right_col = st.columns(2, gap="large")

with left_col:
    show_section_header(
        "Resume Input",
        "Upload your resume or paste the resume text directly."
    )

    resume_file = st.file_uploader(
        "Upload resume file",
        type=["pdf", "docx", "txt"]
    )

    pasted_resume = st.text_area(
        "Paste resume text",
        height=280,
        placeholder="Paste your resume text here..."
    )


with right_col:
    show_section_header(
        "Target Job Description",
        "Paste the CS job description you want to match with."
    )

    job_description = st.text_area(
        "Paste job description",
        height=382,
        placeholder="Paste the full job description here..."
    )


st.markdown("<br>", unsafe_allow_html=True)

analyze_clicked = st.button("Run Match Analysis")


if analyze_clicked:
    resume_text = get_resume_text(resume_file, pasted_resume)

    if not resume_text:
        st.error("Please upload a resume file or paste your resume text.")

    elif not job_description.strip():
        st.error("Please paste the job description.")

    else:
        with st.spinner("Analyzing your resume against the job description..."):
            similarity_score = calculate_similarity(
                resume_text,
                job_description
            )

            skill_result = compare_skills(
                resume_text,
                job_description
            )

            resume_skills = skill_result["resume_skills"]
            job_skills = skill_result["job_skills"]
            matched_skills = skill_result["matched_skills"]
            missing_skills = skill_result["missing_skills"]

            skill_score = calculate_skill_score(
                matched_skills,
                job_skills
            )

            final_score = calculate_final_score(
                similarity_score,
                skill_score,
                SIMILARITY_WEIGHT,
                SKILL_WEIGHT
            )

            match_level = get_match_level(final_score)
            score_message = get_score_message(final_score)
            top_keywords = get_top_keywords(job_description)

            suggestions = get_recommendations(
                final_score,
                missing_skills,
                top_keywords
            )

        st.markdown("---")

        score_col_1, score_col_2, score_col_3 = st.columns(3, gap="large")

        with score_col_1:
            show_score_card(
                final_score,
                "Final Match",
                "Overall resume-job alignment"
            )

        with score_col_2:
            show_score_card(
                similarity_score,
                "NLP Similarity",
                "Full text similarity score"
            )

        with score_col_3:
            show_score_card(
                skill_score,
                "Skill Match",
                "Required skills found in resume"
            )

        st.markdown("<br>", unsafe_allow_html=True)

        show_section_header("Match Summary")
        show_match_summary(match_level, score_message)

        st.markdown("<br>", unsafe_allow_html=True)

        skill_col, gap_col = st.columns(2, gap="large")

        with skill_col:
            show_section_header(
                "Matched Skills",
                "Skills found in both your resume and the job description."
            )

            if matched_skills:
                show_badges(matched_skills, "skill-badge")
            else:
                show_empty_message("No strong matched skills found.")

        with gap_col:
            show_section_header(
                "Missing Skills",
                "Skills requested in the job description but not detected in your resume."
            )

            if missing_skills:
                show_badges(missing_skills, "missing-badge")
            else:
                st.success("No major missing skills found from the job description.")

        st.markdown("<br>", unsafe_allow_html=True)

        show_section_header(
            "Important Job Keywords",
            "Keywords detected from the job description using TF-IDF."
        )

        if top_keywords:
            show_badges(top_keywords, "keyword-badge")
        else:
            show_empty_message("No important keywords found.")

        st.markdown("<br>", unsafe_allow_html=True)

        show_section_header(
            "Resume Improvement Suggestions",
            "Practical suggestions based on your score, missing skills, and job keywords."
        )

        for suggestion in suggestions:
            show_suggestion(suggestion)

        with st.expander("Detected resume skills"):
            if resume_skills:
                show_badges(resume_skills, "skill-badge")
            else:
                show_empty_message("No skills detected from the resume.")

        with st.expander("Detected job skills"):
            if job_skills:
                show_badges(job_skills, "keyword-badge")
            else:
                show_empty_message("No skills detected from the job description.")