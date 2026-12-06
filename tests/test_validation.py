"""Regression tests for duration validation (Issue #2)."""

from datetime import datetime

import pytest

from src.checker import check_availability
from src.validation import validate_duration

NOW = datetime(2030, 1, 14, 9, 0)
TOMORROW_10 = datetime(2030, 1, 15, 10, 0)


@pytest.mark.parametrize("minutes", [1, 120])
def test_valid_durations(minutes):
    assert validate_duration(minutes) is None


@pytest.mark.parametrize("minutes", [-5, 0, 121])
def test_invalid_durations_message(minutes):
    assert validate_duration(minutes) == (
        f"Duration must be between 1 and 120 minutes. You entered {minutes}.")


def test_121_minutes_rejected_end_to_end():
    ok, msg = check_availability("R-201", TOMORROW_10, 121, now=NOW)
    assert not ok
    assert msg == "Duration must be between 1 and 120 minutes. You entered 121."
