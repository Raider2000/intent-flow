"""Opt-in local outcome tracking. Use abstract IDs only."""
import argparse
import json
from pathlib import Path
import re
import runpy

history = runpy.run_path(str(Path(__file__).with_name("history.py")))


def enabled(db):
    return bool(db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='impact'").fetchone())


def enable(db):
    with db:
        db.execute("""CREATE TABLE IF NOT EXISTS impact (
            gap TEXT, task TEXT, cycle TEXT, kind TEXT, item TEXT, payload TEXT,
            recorded TEXT DEFAULT CURRENT_TIMESTAMP, last_event INTEGER NOT NULL,
            PRIMARY KEY(gap,task,cycle,kind,item))""")


def add(db, gap, task, cycle, kind, item, *values):
    if not enabled(db):
        raise ValueError("Enable impact tracking for this project first")
    if not all(re.fullmatch(r"[a-zA-Z0-9._/-]{1,80}", v) for v in (gap, task, cycle, item, *values)):
        raise ValueError("Use short opaque IDs only")
    if len(values) != {"finding": 0, "delivery": 0, "comparison": 4, "effort": 1}.get(kind):
        raise ValueError("Unknown observation or wrong argument count")
    if kind == "comparison":
        before, after, a, b = values
        if before == after or not {a, b} <= {"fail", "pass"}:
            raise ValueError("Expected distinct versions and pass/fail results")
    if kind == "effort" and not re.fullmatch("[1-9][0-9]{0,5}", values[0]):
        raise ValueError("Expected positive whole minutes")
    key = (gap, task, cycle, kind, item)
    payload = json.dumps(values)
    with db:
        db.execute("BEGIN IMMEDIATE")
        state = db.execute("SELECT event FROM events WHERE gap=? AND task=? AND event!='seen' "
                           "ORDER BY id DESC LIMIT 1", (gap, task)).fetchone()
        if not state:
            raise ValueError("Unknown recommendation")
        old = db.execute("SELECT payload FROM impact WHERE gap=? AND task=? AND cycle=? "
                         "AND kind=? AND item=?", key).fetchone()
        if old:
            if old[0] != payload:
                raise ValueError("Conflicting observation ID")
            return
        if kind == "effort" and state[0] == "verified":
            raise ValueError("Record effort before verification")
        db.execute("INSERT INTO impact(gap,task,cycle,kind,item,payload,last_event) "
                   "VALUES(?,?,?,?,?,?,(SELECT MAX(id) FROM events))",
                   (*key, payload))


def summary(db):
    if not enabled(db):
        return {"enabled": False}
    rounds, delivered, minutes = {}, {}, {}

    def bucket(cycle):
        return rounds.setdefault(cycle, dict(events=[], findings=[], deliveries=[], comparisons=[],
                                            improvements=0, regressions=0, verified=[],
                                            after_delivery=[], minutes=None))

    # Interleave observations with transitions even when timestamps match.
    for gap, task, cycle, event, date in db.execute("""
            SELECT gap,task,cycle,event,recorded FROM (
                SELECT gap,task,cycle,event,recorded,id AS seq,0 AS pos FROM events
                UNION ALL
                SELECT gap,task,cycle,kind,recorded,last_event,rowid FROM impact
                WHERE kind='delivery'
            ) ORDER BY seq,pos"""):
        row = bucket(cycle)
        if event == "delivery":
            delivered.setdefault(gap, cycle)
            continue
        row["events"].append([gap, task, event, date])
        if event == "implemented":
            delivered.setdefault(gap, cycle)
        elif event == "verified":
            delivered.pop(gap, None)
            if gap not in row["verified"]:
                row["verified"].append(gap)
        elif event == "seen" and gap in delivered and delivered[gap] != cycle:
            if gap not in row["after_delivery"]:
                row["after_delivery"].append(gap)

    for gap, task, cycle, kind, item, payload in db.execute(
            "SELECT gap,task,cycle,kind,item,payload FROM impact ORDER BY rowid"):
        row = bucket(cycle)
        values = json.loads(payload)
        if kind == "effort":
            n = int(values[0])
            row["minutes"] = (row["minutes"] or 0) + n
            minutes[gap, task] = minutes.get((gap, task), 0) + n
        elif kind == "comparison":
            row["comparisons"].append([gap, task, item, *values])
            row["improvements"] += values[2:] == ["fail", "pass"]
            row["regressions"] += values[2:] == ["pass", "fail"]
        else:
            row["findings" if kind == "finding" else "deliveries"].append([gap, task, item])

    tasks = history["report"](db)
    for task in tasks:
        effort = minutes.get((task["gap"], task["task"]))
        task["recorded_minutes"] = effort
        task["minutes_to_verification"] = effort if task["state"] == "verified" else None
    return dict(enabled=True, tasks=tasks, rounds=rounds)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True, type=Path)
    parser.add_argument("action", choices=["enable", "status", "report", "add"])
    parser.add_argument("args", nargs="*", help="GAP TASK CYCLE KIND ITEM [VALUES...]")
    args = parser.parse_args()
    if not args.project.is_dir():
        parser.error("Expected an existing project directory")
    if (args.action == "add" and len(args.args) < 5) or (args.action != "add" and args.args):
        parser.error("Use add GAP TASK CYCLE KIND ITEM [VALUES...] or a single action")
    db = history["history"](args.project)
    try:
        if args.action == "enable":
            enable(db)
        elif args.action == "add":
            add(db, *args.args)
        print(json.dumps(summary(db) if args.action == "report" else {"enabled": enabled(db)}, indent=2))
    except ValueError as exc:
        parser.error(str(exc))
    finally:
        db.close()


if __name__ == "__main__":
    main()
