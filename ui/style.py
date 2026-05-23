import streamlit as st


def load_custom_css():
    st.markdown(
        """
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

            * {
                font-family: 'Inter', sans-serif;
            }

            .stApp {
                background:
                    radial-gradient(circle at top left, rgba(56, 189, 248, 0.18), transparent 30%),
                    radial-gradient(circle at top right, rgba(168, 85, 247, 0.20), transparent 30%),
                    linear-gradient(135deg, #020617 0%, #0f172a 45%, #111827 100%);
                color: #f8fafc;
            }

            .block-container {
                padding-top: 2rem;
                padding-bottom: 3rem;
                max-width: 1250px;
            }

            h1, h2, h3 {
                color: #f8fafc;
                letter-spacing: -0.03em;
            }

            label, p, span {
                color: #e5e7eb;
            }

            .hero-box {
                background:
                    linear-gradient(135deg, rgba(15, 23, 42, 0.92), rgba(30, 41, 59, 0.82)),
                    linear-gradient(135deg, rgba(56, 189, 248, 0.18), rgba(168, 85, 247, 0.16));
                border: 1px solid rgba(148, 163, 184, 0.25);
                border-radius: 28px;
                padding: 34px 36px;
                margin-bottom: 28px;
                box-shadow:
                    0 24px 80px rgba(0, 0, 0, 0.35),
                    inset 0 1px 0 rgba(255, 255, 255, 0.08);
            }

            .hero-badge {
                display: inline-flex;
                align-items: center;
                gap: 8px;
                background: rgba(34, 211, 238, 0.12);
                color: #67e8f9;
                border: 1px solid rgba(34, 211, 238, 0.30);
                padding: 8px 14px;
                border-radius: 999px;
                font-size: 14px;
                font-weight: 700;
                margin-bottom: 16px;
            }

            .hero-title {
                font-size: 48px;
                line-height: 1.05;
                font-weight: 800;
                margin-bottom: 14px;
                color: #ffffff;
            }

            .gradient-text {
                background: linear-gradient(90deg, #38bdf8, #a78bfa, #facc15);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
            }

            .hero-subtitle {
                color: #cbd5e1;
                font-size: 17px;
                line-height: 1.7;
                max-width: 880px;
                margin-bottom: 0;
            }

            .mini-stat-row {
                display: flex;
                gap: 12px;
                flex-wrap: wrap;
                margin-top: 24px;
            }

            .mini-stat {
                background: rgba(255, 255, 255, 0.08);
                border: 1px solid rgba(255, 255, 255, 0.12);
                border-radius: 16px;
                padding: 12px 16px;
                color: #e2e8f0;
                font-size: 14px;
                font-weight: 600;
            }

            .section-title {
                font-size: 24px;
                font-weight: 800;
                color: #f8fafc;
                margin-bottom: 8px;
            }

            .section-help {
                font-size: 14px;
                color: #94a3b8;
                margin-bottom: 18px;
            }

            .input-panel {
                background: rgba(15, 23, 42, 0.72);
                border: 1px solid rgba(148, 163, 184, 0.22);
                border-radius: 22px;
                padding: 4px 4px 16px 4px;
                box-shadow: 0 18px 60px rgba(0, 0, 0, 0.25);
            }

            textarea {
                background-color: rgba(15, 23, 42, 0.95) !important;
                color: #f8fafc !important;
                border: 1px solid rgba(148, 163, 184, 0.30) !important;
                border-radius: 16px !important;
                font-size: 15px !important;
                line-height: 1.6 !important;
            }

            textarea:focus {
                border: 1px solid #38bdf8 !important;
                box-shadow: 0 0 0 1px rgba(56, 189, 248, 0.45) !important;
            }

            textarea::placeholder {
                color: #64748b !important;
            }

            [data-testid="stFileUploader"] section {
                background: rgba(15, 23, 42, 0.95) !important;
                border: 1px dashed rgba(56, 189, 248, 0.45) !important;
                border-radius: 16px !important;
                padding: 18px !important;
            }

            [data-testid="stFileUploader"] button {
                background: linear-gradient(135deg, #38bdf8, #818cf8) !important;
                color: #020617 !important;
                border-radius: 12px !important;
                border: none !important;
                font-weight: 800 !important;
            }

            .stButton > button {
                width: 100%;
                background: linear-gradient(135deg, #38bdf8, #8b5cf6, #facc15);
                color: #020617;
                border: none;
                border-radius: 18px;
                padding: 16px 28px;
                font-size: 17px;
                font-weight: 900;
                box-shadow: 0 18px 50px rgba(56, 189, 248, 0.25);
                transition: all 0.2s ease;
            }

            .stButton > button:hover {
                transform: translateY(-2px);
                box-shadow: 0 22px 60px rgba(168, 85, 247, 0.35);
                color: #020617;
                border: none;
            }

            .score-card {
                position: relative;
                overflow: hidden;
                background:
                    linear-gradient(135deg, rgba(15, 23, 42, 0.95), rgba(30, 41, 59, 0.86));
                border: 1px solid rgba(148, 163, 184, 0.24);
                border-radius: 24px;
                padding: 26px;
                min-height: 170px;
                box-shadow: 0 20px 70px rgba(0, 0, 0, 0.30);
            }

            .score-card::before {
                content: "";
                position: absolute;
                inset: 0;
                background: radial-gradient(circle at top right, rgba(56, 189, 248, 0.25), transparent 38%);
                pointer-events: none;
            }

            .score-label {
                position: relative;
                color: #94a3b8;
                font-size: 14px;
                font-weight: 700;
                text-transform: uppercase;
                letter-spacing: 0.08em;
                margin-bottom: 18px;
            }

            .score-value {
                position: relative;
                font-size: 46px;
                line-height: 1;
                font-weight: 900;
                color: #ffffff;
                margin-bottom: 10px;
            }

            .score-footnote {
                position: relative;
                color: #cbd5e1;
                font-size: 14px;
            }

            .result-box {
                background: rgba(15, 23, 42, 0.78);
                border: 1px solid rgba(148, 163, 184, 0.22);
                border-left: 5px solid #38bdf8;
                border-radius: 18px;
                padding: 18px 20px;
                margin-bottom: 12px;
                color: #f8fafc;
                box-shadow: 0 14px 45px rgba(0, 0, 0, 0.18);
            }

            .match-level {
                font-size: 24px;
                font-weight: 900;
                margin-bottom: 6px;
                color: #ffffff;
            }

            .match-message {
                color: #cbd5e1;
                font-size: 15px;
            }

            .skill-badge,
            .missing-badge,
            .keyword-badge {
                display: inline-block;
                padding: 9px 14px;
                margin: 6px 6px 6px 0;
                border-radius: 999px;
                font-weight: 800;
                font-size: 13px;
                letter-spacing: 0.01em;
            }

            .skill-badge {
                background: rgba(34, 197, 94, 0.16);
                color: #86efac;
                border: 1px solid rgba(34, 197, 94, 0.35);
            }

            .missing-badge {
                background: rgba(239, 68, 68, 0.16);
                color: #fca5a5;
                border: 1px solid rgba(239, 68, 68, 0.35);
            }

            .keyword-badge {
                background: rgba(56, 189, 248, 0.16);
                color: #7dd3fc;
                border: 1px solid rgba(56, 189, 248, 0.35);
            }

            .suggestion-card {
                background:
                    linear-gradient(135deg, rgba(15, 23, 42, 0.82), rgba(30, 41, 59, 0.65));
                border: 1px solid rgba(250, 204, 21, 0.24);
                border-radius: 18px;
                padding: 16px 18px;
                margin-bottom: 12px;
                color: #f8fafc;
            }

            .suggestion-card span {
                color: #facc15;
                font-weight: 900;
            }

            div[data-testid="stExpander"] {
                background: rgba(15, 23, 42, 0.70);
                border: 1px solid rgba(148, 163, 184, 0.20);
                border-radius: 16px;
            }

            .stAlert {
                border-radius: 16px;
            }

            hr {
                border-color: rgba(148, 163, 184, 0.20);
                margin: 32px 0;
            }
        </style>
        """,
        unsafe_allow_html=True
    )