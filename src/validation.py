"""Input validation for the Smart Campus Room Availability Checker."""

from datetime import datetime


def validate_start(start: datetime, now: datetime) -> str | None:
    """Return an error message, or None if the start time is valid (AC1)."""
    if start <= now:
        return "Start time must be in the future."
    return None


def validate_duration(minutes: int) -> str | None:
    """Return an error message, or None if the duration is valid (AC2, AC6)."""
    if minutes <= 0 or minutes > 120:
        return ("Duration must be between 1 and 120 minutes. "
                f"You entered {minutes}.")
    return None
