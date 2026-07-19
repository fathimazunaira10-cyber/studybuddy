"""Question provider contracts."""
from abc import ABC, abstractmethod
from typing import Any


class QuestionProvider(ABC):
    """Abstract source of quiz questions."""

    @abstractmethod
    def get_questions(
        self, subject: str, difficulty: str, count: int
    ) -> list[dict[str, Any]]:
        """Return unique questions for the requested quiz."""

