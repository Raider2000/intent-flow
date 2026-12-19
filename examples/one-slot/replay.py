"""Compare three known inputs through the same M3 code."""
from returns import audit, process

first = ("a", "drill", 5)
cases = {
    "repeat scan": process([first, first]),
    "lost acknowledgement": process([first], lost_ack={0}),
    "two loans": process([first, ("b", "drill", 5)]),
}
for label, rows in cases.items():
    print(label, audit(rows), [(r[0], r[3], r[4]) for r in rows])
assert all(audit(rows) == [("drill", 5)] * 2 for rows in cases.values())
assert len({tuple(rows) for rows in cases.values()}) == 3
