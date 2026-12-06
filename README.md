# Smart Campus Room Availability Checker

A small command-line tool that checks whether a campus room can be booked for a
given start time and duration. All rooms and bookings are **fictional**.

Course: AI-Driven Software Engineering, Practice 13 (Team Workflow and Collaboration).

| Member | ID | Role |
|---|---|---|
| Dilnara Uzakbayeva | 24B032083 | Author |
| Uldana Imanali | 24B031817 | Reviewer |

## Setup

Requires Python 3.10+ and pytest.

```bash
python -m pip install pytest
```

## Run

```bash
python -m src.main ROOM START MINUTES
python -m src.main R-201 2030-01-15T10:00 60
# AVAILABLE: Available 10:00–11:00.
```

## Test

```bash
python -m pytest -v
```

## Acceptance criteria

- **AC1** A start time in the past is rejected.
- **AC2** Duration must be 1–120 minutes; anything else is rejected.
- **AC3** A request that overlaps an existing booking is unavailable; adjacent intervals (end == start) are allowed.
- **AC4** A blocked room (R-999) is always unavailable.
- **AC5** Checking availability never changes the booking data.
- **AC6** Every rejection gives the user a clear message that says what was wrong.

## Project layout

| File | Purpose |
|---|---|
| `src/data.py` | Fictional rooms, bookings, blocked room R-999 |
| `src/validation.py` | Start-time and duration checks (AC1, AC2, AC6) |
| `src/checker.py` | Availability: blocked room, overlap, adjacent intervals (AC3–AC5) |
| `src/main.py` | Command-line entry point |
| `tests/` | pytest tests |
