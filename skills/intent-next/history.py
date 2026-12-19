"""Local Intent Next history. Store opaque IDs only, never prompts or project text."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3

TRANSITIONS = {
    None: {"suggested"},
    "suggested": {"accepted", "rejected", "withdrawn"},
    "accepted": {"started", "implemented", "rejected", "withdrawn"},
    "started": {"implemented", "withdrawn"},
    "implemented": {"verified", "withdrawn"},
    "withdrawn": set(), "verified": set(), "rejected": set(),
}


def history(project):
    key = hashlib.sha256(os.path.normcase(str(Path(project).resolve())).encode()).hexdigest()
    folder = Path.home() / ".intent-next"
    folder.mkdir(mode=0o700, exist_ok=True)
    db = sqlite3.connect(folder / (key + ".sqlite3"), timeout=10)
    db.execute("""CREATE TABLE IF NOT EXISTS events (
        id INTEGER PRIMARY KEY, gap TEXT, task TEXT, cycle TEXT, event TEXT,
        recorded TEXT DEFAULT CURRENT_TIMESTAMP, UNIQUE(gap, task, cycle, event))""")
    return db


def record(db, gap, task, cycle, event):
    if not all(re.fullmatch(r"[a-zA-Z0-9._/-]{1,80}", v) for v in (gap, task, cycle)):
        raise ValueError("Use short opaque IDs only")
    with db:
        db.execute("BEGIN IMMEDIATE")
        row = db.execute("SELECT event FROM events WHERE gap=? AND task=? AND event!='seen' "
                         "ORDER BY id DESC LIMIT 1", (gap, task)).fetchone()
        state = row[0] if row else None
        if event == state:
            return
        if event == "seen":
            if state not in ("suggested", "accepted", "started", "implemented"):
                raise ValueError("No active recommendation")
        elif event not in TRANSITIONS[state]:
            raise ValueError(f"Invalid transition from {state} to {event}")
        db.execute("INSERT OR IGNORE INTO events(gap,task,cycle,event) VALUES(?,?,?,?)",
                   (gap, task, cycle, event))


def report(db):
    tasks, observations = {}, {}

    def snapshot(row):
        cycles = observations[row["gap"]]
        row.update(cycles=len(cycles), last_observed_cycle=next(reversed(cycles), None),
                   recurring=bool(TRANSITIONS[row["state"]]) and len(cycles) >= 2)

    for gap, task, cycle, event, date in db.execute(
            "SELECT gap,task,cycle,event,recorded FROM events ORDER BY id"):
        cycles = observations.setdefault(gap, {})
        if event in ("suggested", "seen"):
            cycles.pop(cycle, None)
            cycles[cycle] = None
        if event != "seen":
            tasks[gap, task] = dict(gap=gap, task=task, state=event, updated=date)
            if not TRANSITIONS[event]:
                snapshot(tasks[gap, task])
        if event == "verified":
            cycles.clear()
    for row in tasks.values():
        if TRANSITIONS[row["state"]]:
            snapshot(row)
    return list(tasks.values())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True, type=Path)
    parser.add_argument("event", choices=["report", "log", "seen"] + list(TRANSITIONS)[1:])
    parser.add_argument("ids", nargs="*")
    args = parser.parse_args()
    if not args.project.is_dir():
        parser.error("Expected an existing project directory")
    read = args.event in ("report", "log")
    if len(args.ids) != (0 if read else 3):
        parser.error("Use report/log alone or EVENT GAP TASK CYCLE")
    db = history(args.project)
    try:
        if not read:
            record(db, *args.ids, args.event)
        result = (db.execute("SELECT gap,task,cycle,event,recorded FROM events ORDER BY id").fetchall()
                  if args.event == "log" else report(db))
        print(json.dumps(result, indent=2))
    except ValueError as exc:
        parser.error(str(exc))
    finally:
        db.close()


if __name__ == "__main__":
    main()
