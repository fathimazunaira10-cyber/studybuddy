"""Quiz scoring helpers."""


def percentage(correct: int, total: int) -> float:
    """Return a percentage, safely handling an empty quiz."""
    return round((correct / total) * 100, 1) if total else 0.0


def grade(value: float) -> str:
    """Convert a percentage to a letter grade."""
    if value >= 90:
        return "A"
    if value >= 80:
        return "B"
    if value >= 70:
        return "C"
    if value >= 60:
        return "D"
    return "F"


def feedback(value: float) -> tuple[str, str]:
    """Return a message and Streamlit alert type."""
    if value >= 90:
        return "Outstanding work — you’ve mastered this topic! 🌟", "success"
    if value >= 70:
        return "Great progress! Review a few answers and aim even higher. 💪", "success"
    if value >= 50:
        return "Good effort. A little focused review will make a big difference. 📚", "warning"
    return "Keep going — every attempt builds your knowledge. You’ve got this! 🚀", "error"

