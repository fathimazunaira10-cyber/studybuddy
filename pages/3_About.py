"""About page."""
import streamlit as st

from modules.utils import configure_page

configure_page("About · AI Study Buddy", "ℹ️")
st.title("ℹ️ About AI Study Buddy")
st.markdown(
    """
AI Study Buddy is a friendly, local-first practice app designed to make revision
focused and rewarding. Choose a subject, complete a randomized quiz, and learn
from an explanation after every attempt.

### What’s included

- 📚 Six subjects with easy, medium, and hard questions
- 🔀 Random questions and answer order on every quiz
- 📈 Results, grading, visual feedback, and persistent history
- 🔍 A detailed answer review to support active learning
- 🤖 An OpenAI-ready provider interface for future AI-generated questions

### Privacy

Your quiz history stays in this project’s local `history/quiz_history.json` file.
No account, API key, or network connection is required.
"""
)
st.info("💡 Tip: Regular short quizzes are often more effective than one long cram session.")

