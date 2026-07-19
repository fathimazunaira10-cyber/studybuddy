"""Saved quiz history page."""
import pandas as pd
import streamlit as st

from modules.history import HistoryStore
from modules.utils import ROOT, configure_page

configure_page("History · AI Study Buddy", "📊")
store = HistoryStore(ROOT / "history" / "quiz_history.json")

st.title("📊 Quiz History")
st.write("See how your practice is adding up over time.")
attempts = store.load()

if not attempts:
    st.info("No quiz attempts yet. Complete a quiz and your results will appear here.")
    if st.button("🚀 Start your first quiz", type="primary"):
        st.switch_page("pages/1_Quiz.py")
else:
    frame = pd.DataFrame(attempts)
    frame["date"] = pd.to_datetime(frame["date"], errors="coerce").dt.strftime(
        "%d %b %Y, %H:%M"
    )
    frame = frame.rename(columns={
        "date": "Date", "subject": "Subject", "difficulty": "Difficulty",
        "score": "Score", "percentage": "Percentage", "time": "Time",
    })
    frame["Percentage"] = frame["Percentage"].map(lambda value: f"{value}%")
    st.dataframe(frame.iloc[::-1], width="stretch", hide_index=True)
    st.write("")
    with st.expander("🗑️ Clear history"):
        st.warning("This permanently removes every saved quiz attempt.")
        confirm = st.checkbox("I understand and want to clear my history")
        if st.button("Clear all history", disabled=not confirm):
            store.clear()
            st.success("Quiz history cleared.")
            st.rerun()
