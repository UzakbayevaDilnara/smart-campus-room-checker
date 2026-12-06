"""Baseline tests for AC1-AC5. Uses fictional data and a fixed "now"."""

import copy
from datetime import datetime

from src import data
from src.checker import check_availability

NOW = datetime(2030, 1, 14, 9, 0)
TOMORROW_10 = datetime(2030, 1, 15, 10, 0)


def test_ac1_past_start_rejected():
    ok, msg = check_availability("R-201", datetime(2030, 1, 13, 10, 0), 60, now=NOW)
    assert not ok
    assert msg == "Start time must be in the future."


def test_ac2_valid_duration_available():
    ok, msg = check_availability("R-201", TOMORROW_10, 60, now=NOW)
    assert ok
    assert msg == "Available 10:00–11:00."


def test_ac2_too_long_rejected():
    ok, _ = check_availability("R-201", TOMORROW_10, 121, now=NOW)
    assert not ok


def test_ac3_overlap_unavailable():
    ok, msg = check_availability("R-101", datetime(2030, 1, 15, 10, 30), 60, now=NOW)
    assert not ok
    assert msg == "Overlaps booking 10:00–11:00."


def test_ac3_adjacent_available():
    ok, msg = check_availability("R-101", datetime(2030, 1, 15, 11, 0), 60, now=NOW)
    assert ok
    assert msg == "Available 11:00–12:00."


def test_ac4_blocked_room_unavailable():
    ok, msg = check_availability("R-999", TOMORROW_10, 60, now=NOW)
    assert not ok
    assert msg.startswith("Room R-999 is blocked")


def test_ac5_bookings_unchanged():
    before = copy.deepcopy(data.BOOKINGS)
    check_availability("R-101", datetime(2030, 1, 15, 10, 30), 60, now=NOW)
    check_availability("R-101", datetime(2030, 1, 15, 11, 0), 60, now=NOW)
    check_availability("R-999", TOMORROW_10, 60, now=NOW)
    assert data.BOOKINGS == before
