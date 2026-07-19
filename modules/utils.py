"""Shared UI and formatting utilities."""
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
SUBJECTS = {
    "English": "english",
    "Mathematics": "maths",
    "Biology": "biology",
    "Chemistry": "chemistry",
    "Geography": "geography",
    "Arabic Language": "arabic",
}


def configure_page(title: str, icon: str = "🤖") -> None:
    """Set page metadata and apply the shared visual theme."""
    st.set_page_config(page_title=title, page_icon=icon, layout="wide")
    st.markdown(
        """<style>
        .stApp {background: linear-gradient(135deg,#f8faff 0%,#eef2ff 100%);}
        .hero {padding:3rem 2rem;border-radius:24px;color:white;text-align:center;
          background:linear-gradient(120deg,#5b5bd6,#8b5cf6);box-shadow:0 12px 35px #6366f133;}
        .hero h1 {font-size:3.2rem;margin:.2rem}.hero p {font-size:1.2rem;opacity:.92}
        [data-testid='stMetric'] {background:white;padding:1rem;border-radius:16px;
          border:1px solid #e8eaf6;box-shadow:0 5px 18px #2020600d;}
        .question-card {background:white;padding:1.5rem;border-radius:18px;
          border:1px solid #e5e7eb;margin:.8rem 0 1.2rem;}
        .small-muted {color:#64748b;text-align:center}
        div.stButton > button {border-radius:12px;font-weight:700;min-height:3rem;}
        </style>""",
        unsafe_allow_html=True,
    )


def format_duration(seconds: float) -> str:
    """Format seconds as minutes and seconds."""
    whole = max(0, int(seconds))
    return f"{whole // 60}m {whole % 60}s"

