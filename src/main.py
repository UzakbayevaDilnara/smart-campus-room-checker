"""Command-line entry point.

Usage: python -m src.main ROOM START MINUTES
Example: python -m src.main R-201 2030-01-15T10:00 60
"""

import sys
from datetime import datetime

from src.checker import check_availability


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(__doc__.strip())
        return 2
    room_id, start_text, minutes_text = argv
    try:
        start = datetime.fromisoformat(start_text)
        minutes = int(minutes_text)
    except ValueError:
        print("NOT AVAILABLE: Start must be YYYY-MM-DDTHH:MM and minutes a whole number.")
        return 2

    ok, message = check_availability(room_id, start, minutes)
    print(("AVAILABLE: " if ok else "NOT AVAILABLE: ") + message)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
