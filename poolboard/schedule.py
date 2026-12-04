"""Opening sessions for the Riverside Community Pool."""
import csv
from dataclasses import dataclass
from datetime import datetime, time
from pathlib import Path

DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


@dataclass(frozen=True)
class Session:
    day: str
    name: str
    start: time
    end: time
    lanes: int


def load(path: Path) -> list[Session]:
    sessions = []
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            sessions.append(Session(
                day=row["day"],
                name=row["session"],
                start=time.fromisoformat(row["start"]),
                end=time.fromisoformat(row["end"]),
                lanes=int(row["lanes"]),
            ))
    return sessions


def is_open(session: Session, when: datetime) -> bool:
    """True while the session is running at the given moment."""
    day = DAYS[when.weekday()]
    now = when.time()
    if session.end > session.start:
        return day == session.day and session.start <= now < session.end
    # the session runs past midnight into the next day
    next_day = DAYS[(DAYS.index(session.day) + 1) % 7]
    return (day == session.day and now >= session.start) or (day == next_day and now < session.end)

def sessions_on(sessions: list[Session], day: str) -> list[Session]:
    return sorted((s for s in sessions if s.day == day), key=lambda s: s.start)
