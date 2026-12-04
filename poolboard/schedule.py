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
    if DAYS[when.weekday()] != session.day:
        return False
    return session.start <= when.time() <= session.end


def sessions_on(sessions: list[Session], day: str) -> list[Session]:
    return sorted((s for s in sessions if s.day == day), key=lambda s: s.start)
