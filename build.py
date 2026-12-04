"""Builds the site into _site/index.html."""
from datetime import datetime, timezone
from pathlib import Path

from poolboard.schedule import load
from poolboard.site import render

out = Path("_site")
out.mkdir(exist_ok=True)
html = render(load(Path("data/schedule.csv")), datetime.now(timezone.utc))
(out / "index.html").write_text(html, encoding="utf-8")
print(f"Wrote {out / 'index.html'} ({len(html)} bytes)")
