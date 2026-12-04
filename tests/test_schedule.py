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
