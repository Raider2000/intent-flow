"""Replay P1 without changing the shipped tests."""
from datetime import datetime

from reminders import recipients

parse = datetime.fromisoformat
roster = [
    ("Ari", parse("2026-07-07T00:30+02:00")),
    ("Bo", parse("2026-07-07T09:00+02:00")),
    ("Cy", parse("2026-07-08T00:15+02:00")),
]
actual = recipients(roster, parse("2026-07-06T16:00+00:00"))
expected = ["Ari", "Bo"]
print("Selected:", actual)
print("Local roster:", expected)
print("Match:", actual == expected)
