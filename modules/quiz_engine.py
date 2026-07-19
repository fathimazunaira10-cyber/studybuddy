"""Quiz evaluation logic independent of Streamlit."""
from typing import Any

from modules.scoring import grade, percentage


def evaluate(
    questions: list[dict[str, Any]], answers: list[str]
) -> dict[str, Any]:
    """Evaluate submitted answers and create review records."""
    reviews = []
    for question, answer in zip(questions, answers, strict=False):
        reviews.append(
            {
                "question": question["question"],
                "your_answer": answer,
                "correct_answer": question["answer"],
                "explanation": question["explanation"],
                "is_correct": answer == question["answer"],
            }
        )
    correct = sum(item["is_correct"] for item in reviews)
    total = len(questions)
    value = percentage(correct, total)
    return {
        "correct": correct,
        "incorrect": total - correct,
        "total": total,
        "percentage": value,
        "grade": grade(value),
        "reviews": reviews,
    }

