from datetime import datetime
from pathlib import Path

from poolboard.schedule import load
from poolboard.site import render


def test_page_lists_every_session():
    html = render(load(Path("data/schedule.csv")), datetime(2026, 12, 4, 12, 0))
    assert html.count('class="card"') == 17
    assert "Late swim" in html
