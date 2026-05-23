import streamlit as st


def show_hero():
    hero_html = """
<div class="hero-box">
    <div class="hero-badge">⚡ CS Career Intelligence Tool</div>
    <div class="hero-title">
        AI Resume Matcher for <span class="gradient-text">CS Jobs</span>
    </div>
    <p class="hero-subtitle">
        Compare your resume with a job description using NLP similarity,
        skill extraction, missing skill detection, and job keyword analysis.
        Built for Computer Science, AI, ML, Data, Software, and Cloud roles.
    </p>
    <div class="mini-stat-row">
        <div class="mini-stat">TF-IDF Matching</div>
        <div class="mini-stat">Cosine Similarity</div>
        <div class="mini-stat">Skill Gap Analysis</div>
        <div class="mini-stat">CS Job Focused</div>
    </div>
</div>
"""
    st.markdown(hero_html, unsafe_allow_html=True)


def show_section_header(title, help_text=None):
    if help_text:
        header_html = f"""
<div class="section-header">
    <div class="section-title">{title}</div>
    <div class="section-help">{help_text}</div>
</div>
"""
    else:
        header_html = f"""
<div class="section-header">
    <div class="section-title">{title}</div>
</div>
"""

    st.markdown(header_html, unsafe_allow_html=True)


def show_score_card(score, title, note):
    card_html = f"""
<div class="score-card">
    <div class="score-label">{title}</div>
    <div class="score-value">{score}%</div>
    <div class="score-footnote">{note}</div>
</div>
"""
    st.markdown(card_html, unsafe_allow_html=True)


def show_match_summary(level, message):
    summary_html = f"""
<div class="result-box">
    <div class="match-level">{level}</div>
    <div class="match-message">{message}</div>
</div>
"""
    st.markdown(summary_html, unsafe_allow_html=True)


def show_result_box(text):
    box_html = f"""
<div class="result-box">
    {text}
</div>
"""
    st.markdown(box_html, unsafe_allow_html=True)


def show_badges(items, badge_class):
    if not items:
        return

    badge_html = ""

    for item in items:
        badge_html += f'<span class="{badge_class}">{item}</span>'

    st.markdown(badge_html, unsafe_allow_html=True)


def show_suggestion(text):
    suggestion_html = f"""
<div class="suggestion-card">
    <span>Action:</span> {text}
</div>
"""
    st.markdown(suggestion_html, unsafe_allow_html=True)


def show_empty_message(message):
    st.info(message)