# AI Study Buddy

A modern, local-first Streamlit quiz application with six subjects, randomized
questions, detailed answer reviews, visual results, and persistent quiz history.

## Requirements

- Python 3.12 or newer
- pip

## Run locally

```bash
cd study_buddy
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

The app does not need an API key or internet access after installation. Quiz
attempts are saved locally to `history/quiz_history.json`.

## Features

- English, Mathematics, Biology, Chemistry, Geography, and Arabic Language
- Easy, medium, and hard modes with 5–20 questions
- Randomized questions and answer choices without duplicates
- Score, percentage, grade, elapsed time, and Plotly answer chart
- Detailed review with correct answers and explanations
- Persistent history with a confirmation step before clearing
- Provider abstraction ready for future OpenAI-generated questions

## Architecture

`JSONQuestionProvider` is the default offline source. `AIQuestionProvider`
implements the same `QuestionProvider` interface and intentionally raises
`NotImplementedError` until OpenAI integration is configured. The UI and quiz
engine are independent of the source, so a future provider can be substituted
without rewriting quiz behavior.

## Question format

Each file in `data/` contains records with `question`, four `choices`, `answer`,
`explanation`, and `difficulty`. The extra difficulty field enables filtering.

