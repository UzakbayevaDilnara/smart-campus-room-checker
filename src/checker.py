"""Room availability logic (AC3-AC5).

The checker only reads the booking data; it never changes it (AC5).
"""

from datetime import datetime, timedelta

from src.data import BLOCKED_ROOMS, BOOKINGS, ROOMS
from src.validation import validate_duration, validate_start


def _fmt(t: datetime) -> str:
    return t.strftime("%H:%M")


def check_availability(room_id: str, start: datetime, minutes: int,
                       now: datetime | None = None) -> tuple[bool, str]:
    """Return (available, message) for a requested booking."""
    now = now or datetime.now()

    error = validate_start(start, now)
    if error:
        return False, error

    error = validate_duration(minutes)
    if error:
        return False, error

    if room_id not in ROOMS:
        return False, f"Unknown room {room_id}."

    if room_id in BLOCKED_ROOMS:
        return False, f"Room {room_id} is blocked and cannot be booked."

    end = start + timedelta(minutes=minutes)
    for b_room, b_start, b_end in BOOKINGS:
        # Half-open intervals: adjacent bookings (end == start) do not overlap.
        if b_room == room_id and start < b_end and b_start < end:
            return False, f"Overlaps booking {_fmt(b_start)}–{_fmt(b_end)}."

    return True, f"Available {_fmt(start)}–{_fmt(end)}."
