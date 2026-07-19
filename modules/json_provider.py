"""JSON-backed question provider."""
import json
import random
from pathlib import Path
from typing import Any

from modules.question_provider import QuestionProvider


class JSONQuestionProvider(QuestionProvider):
    """Load and validate questions from local JSON files."""

    def __init__(self, data_dir: Path) -> None:
        self.data_dir = data_dir

    def get_questions(
        self, subject: str, difficulty: str, count: int
    ) -> list[dict[str, Any]]:
        path = self.data_dir / f"{subject}.json"
        if not path.exists():
            raise ValueError(f"Question bank not found for {subject}.")
        try:
            records = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise ValueError(f"Could not read the {subject} question bank.") from exc
        valid = [q for q in records if self._valid(q) and q["difficulty"] == difficulty]
        unique = list({q["question"]: q for q in valid}.values())
        if len(unique) < count:
            raise ValueError(
                f"Only {len(unique)} {difficulty} questions are available. "
                "Please choose a smaller quiz."
            )
        selected = random.sample(unique, count)
        for question in selected:
            question["choices"] = random.sample(question["choices"], 4)
        return selected

    @staticmethod
    def _valid(question: Any) -> bool:
        required = {"question", "choices", "answer", "explanation", "difficulty"}
        return (
            isinstance(question, dict)
            and required.issubset(question)
            and isinstance(question["choices"], list)
            and len(question["choices"]) == 4
            and question["answer"] in question["choices"]
            and question["difficulty"] in {"Easy", "Medium", "Hard"}
        )

