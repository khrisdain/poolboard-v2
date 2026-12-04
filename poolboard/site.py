"""Renders the weekly timetable as one static HTML page."""
from datetime import datetime
from html import escape

from poolboard.schedule import DAYS, Session, sessions_on

CARDS_PER_ROW = 3

def chunks(items: list, size: int):
    """Splits items into rows of size. itertools.batched needs Python 3.12"""
    for i in range(0, len(items), size):
        yield items[i:i + size]


def card(s: Session) -> str:
    return (f'<div class="card"><b>{escape(s.name)}</b>'
            f'<span>{s.start:%H:%M} to {s.end:%H:%M}</span>'
            f'<small>{s.lanes} lanes</small></div>')


def render(sessions: list[Session], built: datetime) -> str:
    parts = ["<!doctype html><html><head><meta charset='utf-8'>",
             "<title>Riverside Pool timetable</title>",
             "<style>body{font-family:sans-serif;max-width:900px;margin:2rem auto}"
             ".row{display:flex;gap:1rem;margin:.5rem 0}"
             ".card{border:1px solid #ccc;border-radius:8px;padding:.6rem;flex:1;"
             "display:flex;flex-direction:column}</style></head><body>",
             "<h1>Riverside Community Pool</h1>"]
    for day in DAYS:
        parts.append(f"<h2>{day}</h2>")
        for row in chunks(sessions_on(sessions, day), CARDS_PER_ROW):
            parts.append('<div class="row">' + "".join(card(s) for s in row) + "</div>")
    parts.append(f"<p><small>Built {built:%Y-%m-%d %H:%M} UTC</small></p></body></html>")
    return "\n".join(parts)
