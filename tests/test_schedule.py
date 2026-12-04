from datetime import datetime, time
from pathlib import Path

from poolboard.schedule import Session, is_open, load, sessions_on

LAP = Session("Mon", "Early lap swim", time(6, 0), time(8, 0), 6)


def test_open_during_the_session():
    # Monday Dec 7, 2026 at 07:15
    assert is_open(LAP, datetime(2026, 12, 7, 7, 15))


def test_closed_on_another_day():
    # Tuesday Dec 8, 2026 at 07:15
    assert not is_open(LAP, datetime(2026, 12, 8, 7, 15))


def test_loads_the_timetable():
    sessions = load(Path("data/schedule.csv"))
    assert len(sessions) == 17
    assert [s.name for s in sessions_on(sessions, "Sat")] == ["Swim club", "Family swim", "Lap swim"]

LATE = Session("Fri", "Late swim", time(22, 0), time(0, 30), 4)

def test_closed_at_the_end_time():
    assert not is_open(LAP, datetime(2026, 12, 7, 8, 0))


def test_late_swim_is_open_before_midnight():
    #Friday Dec 11 at 23:30
    assert is_open(LATE, datetime(2026, 12, 11, 23, 30))


def test_late_swim_is_open_after_midnight():
    #Saturday Dec 12 at 00:15
    assert is_open(LATE, datetime(2026, 12, 12, 0, 15))


def test_late_swim_closes_at_half_past_midnight():
    assert not is_open(LATE, datetime(2026, 12, 12, 0, 30))
