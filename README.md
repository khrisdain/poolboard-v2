# poolboard

Builds the weekly timetable website for the Riverside Community Pool (Python, standard library only).

```
python build.py          # writes _site/index.html
pytest -q                # runs the tests
```

The timetable lives in `data/schedule.csv`. The site is published to GitHub Pages from `main`.

## Rules

1. The site supports **Python 3.11, 3.12 and 3.13** (the front desk PC still runs 3.11).
2. A session is open from its start time up to, but **not including**, its end time.
3. A session that ends after midnight (Friday Late swim, 22:00 to 00:30) is **open past midnight** into Saturday.
4. Nothing reaches `main` without a pull request and passing tests.
5. Every publish to the live site is **approved by the pool manager** first.
