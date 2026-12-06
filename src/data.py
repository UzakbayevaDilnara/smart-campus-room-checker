"""Fictional data for the Smart Campus Room Availability Checker.

All rooms and bookings are invented for this exercise. No real campus data.
"""

from datetime import datetime

ROOMS = {
    "R-101": "Lecture room, 40 seats",
    "R-201": "Seminar room, 20 seats",
    "R-305": "Computer lab, 30 seats",
    "R-999": "Storage (blocked for maintenance)",
}

BLOCKED_ROOMS = {"R-999"}

# Each booking: (room_id, start, end). Intervals are half-open: [start, end).
BOOKINGS = [
    ("R-101", datetime(2030, 1, 15, 10, 0), datetime(2030, 1, 15, 11, 0)),
    ("R-305", datetime(2030, 1, 15, 14, 0), datetime(2030, 1, 15, 15, 30)),
]
