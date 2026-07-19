"""Persistent quiz history storage."""
import json
from pathlib import Path
from typing import Any


class HistoryStore:
    """Read and append quiz attempts in a local JSON document."""

    def __init__(self, path: Path) -> None:
        self.path = path

    def load(self) -> list[dict[str, Any]]:
        """Load attempts, returning an empty list for invalid storage."""
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
            return data if isinstance(data, list) else []
        except (FileNotFoundError, OSError, json.JSONDecodeError):
            return []

    def append(self, attempt: dict[str, Any]) -> None:
        """Persist one quiz attempt."""
        attempts = self.load()
        attempts.append(attempt)
        self._write(attempts)

    def clear(self) -> None:
        """Remove all saved attempts."""
        self._write([])

    def _write(self, attempts: list[dict[str, Any]]) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(
            json.dumps(attempts, indent=2, ensure_ascii=False), encoding="utf-8"
        )

