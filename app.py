"""AI Study Buddy landing page."""
import streamlit as st

from modules.utils import configure_page

configure_page("AI Study Buddy", "🧠")

st.markdown(
    """<div class="hero"><div style="font-size:4rem">🧠✨</div>
    <h1>AI Study Buddy</h1>
    <p>Learn smarter with focused quizzes, instant explanations, and progress tracking.</p>
    </div>""",
    unsafe_allow_html=True,
)
st.write("")
left, center, right = st.columns([1, 2, 1])
with center:
    if st.button("🚀 Start Quiz", type="primary", width="stretch"):
        st.switch_page("pages/1_Quiz.py")
    st.markdown(
        '<p class="small-muted">No sign-up or API key needed — choose a subject and begin.</p>',
        unsafe_allow_html=True,
    )

st.write("")
col1, col2, col3 = st.columns(3)
with col1:
    st.info("🎯 **Focused practice**\n\nSix subjects and three difficulty levels.")
with col2:
    st.success("💡 **Learn as you go**\n\nClear explanations for every answer.")
with col3:
    st.warning("📈 **Track progress**\n\nReview scores and previous attempts.")
