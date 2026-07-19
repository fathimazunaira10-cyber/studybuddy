"""Quiz setup, play, results, and answer review page."""
from datetime import datetime
import time

import plotly.graph_objects as go
import streamlit as st

from modules.history import HistoryStore
from modules.json_provider import JSONQuestionProvider
from modules.quiz_engine import evaluate
from modules.scoring import feedback
from modules.utils import ROOT, SUBJECTS, configure_page, format_duration

configure_page("Quiz · AI Study Buddy", "📝")
provider = JSONQuestionProvider(ROOT / "data")
history_store = HistoryStore(ROOT / "history" / "quiz_history.json")


def reset_quiz() -> None:
    """Return the page to setup mode."""
    for key in ("quiz_questions", "quiz_answers", "quiz_index", "quiz_started",
                "quiz_result", "quiz_start_time", "quiz_saved"):
        st.session_state.pop(key, None)


def start_quiz(subject: str, difficulty: str, count: int) -> None:
    """Initialize session state with a fresh quiz."""
    questions = provider.get_questions(SUBJECTS[subject], difficulty, count)
    st.session_state.update(
        quiz_questions=questions,
        quiz_answers=[],
        quiz_index=0,
        quiz_started=True,
        quiz_start_time=time.time(),
        quiz_subject=subject,
        quiz_difficulty=difficulty,
        quiz_saved=False,
    )


def finish_quiz() -> None:
    """Score and persist the current attempt exactly once."""
    result = evaluate(st.session_state.quiz_questions, st.session_state.quiz_answers)
    elapsed = time.time() - st.session_state.quiz_start_time
    result["seconds"] = elapsed
    st.session_state.quiz_result = result
    if not st.session_state.quiz_saved:
        history_store.append(
            {
                "date": datetime.now().astimezone().isoformat(timespec="seconds"),
                "subject": st.session_state.quiz_subject,
                "difficulty": st.session_state.quiz_difficulty,
                "score": f"{result['correct']}/{result['total']}",
                "percentage": result["percentage"],
                "time": format_duration(elapsed),
            }
        )
        st.session_state.quiz_saved = True


st.title("📝 Quiz Challenge")

if "quiz_result" in st.session_state:
    result = st.session_state.quiz_result
    st.subheader("🎉 Your Results")
    cols = st.columns(6)
    values = [
        ("Score", f"{result['correct']}/{result['total']}"),
        ("Percentage", f"{result['percentage']}%"),
        ("Grade", result["grade"]),
        ("Time", format_duration(result["seconds"])),
        ("Correct", result["correct"]),
        ("Incorrect", result["incorrect"]),
    ]
    for column, (label, value) in zip(cols, values, strict=True):
        column.metric(label, value)

    chart_col, message_col = st.columns([1, 1])
    with chart_col:
        figure = go.Figure(
            data=[go.Pie(
                labels=["Correct", "Incorrect"],
                values=[result["correct"], result["incorrect"]],
                hole=0.58,
                marker_colors=["#22c55e", "#ef4444"],
                textinfo="label+percent",
            )]
        )
        figure.update_layout(margin=dict(l=10, r=10, t=35, b=10), height=320,
                             title="Answer breakdown", showlegend=False)
        st.plotly_chart(figure, width="stretch")
    with message_col:
        message, alert = feedback(result["percentage"])
        getattr(st, alert)(message)
        st.write("Use the review below to turn every missed question into progress.")
        st.write("")
        if st.button("🔄 Take Another Quiz", type="primary", width="stretch"):
            reset_quiz()
            st.rerun()

    st.divider()
    st.subheader("🔍 Review Answers")
    for number, review in enumerate(result["reviews"], 1):
        icon = "✅" if review["is_correct"] else "❌"
        with st.expander(f"{icon} {number}. {review['question']}"):
            if review["is_correct"]:
                st.success(f"Your answer: {review['your_answer']}")
            else:
                st.error(f"Your answer: {review['your_answer']}")
            st.info(f"Correct answer: {review['correct_answer']}")
            st.write(f"**Explanation:** {review['explanation']}")

elif st.session_state.get("quiz_started"):
    index = st.session_state.quiz_index
    questions = st.session_state.quiz_questions
    question = questions[index]
    st.caption(
        f"{st.session_state.quiz_subject} · {st.session_state.quiz_difficulty}"
    )
    st.write(f"**Question {index + 1} of {len(questions)}**")
    st.progress((index + 1) / len(questions))
    st.markdown(
        f'<div class="question-card"><h3>{question["question"]}</h3></div>',
        unsafe_allow_html=True,
    )
    choice = st.radio(
        "Choose your answer:", question["choices"], index=None,
        key=f"answer_{index}",
    )
    left, right = st.columns([3, 1])
    with right:
        label = "Finish Quiz 🏁" if index == len(questions) - 1 else "Next Question →"
        if st.button(label, type="primary", width="stretch"):
            if choice is None:
                st.warning("Please select an answer before continuing.")
            else:
                st.session_state.quiz_answers.append(choice)
                if index == len(questions) - 1:
                    finish_quiz()
                else:
                    st.session_state.quiz_index += 1
                st.rerun()
    with left:
        if st.button("Cancel quiz"):
            reset_quiz()
            st.rerun()

else:
    st.write("Set up a practice session that matches your goals.")
    with st.container(border=True):
        col1, col2 = st.columns(2)
        with col1:
            subject = st.selectbox("📚 Subject", list(SUBJECTS))
        with col2:
            difficulty = st.selectbox("🎚️ Difficulty", ["Easy", "Medium", "Hard"])
        count = st.slider("🔢 Number of Questions", 5, 20, 10)
        if st.button("🚀 Start Quiz", type="primary", width="stretch"):
            try:
                start_quiz(subject, difficulty, count)
                st.rerun()
            except ValueError as exc:
                st.error(str(exc))
