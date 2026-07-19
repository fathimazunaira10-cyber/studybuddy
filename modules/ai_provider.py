"""Future OpenAI-powered question provider."""
from typing import Any

from modules.question_provider import QuestionProvider


class AIQuestionProvider(QuestionProvider):
    """Placeholder provider for a future OpenAI integration."""

    def __init__(self, api_key: str | None = None) -> None:
        self.api_key = api_key

    def get_questions(
        self, subject: str, difficulty: str, count: int
    ) -> list[dict[str, Any]]:
        # TODO: Integrate the OpenAI Responses API and validate its JSON output.
        raise NotImplementedError("AI question generation is not enabled yet.")

