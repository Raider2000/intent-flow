"""Score a completed batch after all rubric decisions have been recorded."""
import json
from pathlib import Path
import sys

from prompt import CASES


def report(folder):
    missed = json.loads((folder / "missed.json").read_text("utf8"))
    columns = [(agent, variant) for agent in ("Claude", "Codex")
               for variant in ("baseline", "skill")]
    if set(missed) != set(CASES):
        raise ValueError("Provide every case")
    for case, rows in missed.items():
        if not isinstance(rows, list) or len(rows) != 4 or len(CASES[case]["checks"]) != 8:
            raise ValueError(case)
        for ids in rows:
            if not isinstance(ids, str) or len(set(ids)) != len(ids) or set(ids) - set("12345678"):
                raise ValueError((case, ids))
    key = json.loads((folder / "key.json").read_text("utf8"))
    totals = [0] * 4
    over = [0] * 4
    print("case | Claude baseline | Claude skill | Codex baseline | Codex skill")
    for case, rows in missed.items():
        scores = {}
        for label, ids in zip("ABCD", rows):
            name = case + label
            answer = (folder / (name + ".txt")).read_text("utf8")
            if not answer.strip():
                raise ValueError(name)
            col = columns.index(tuple(key[name]))
            scores[col] = 8 - len(ids)
            over[col] += len(answer.split()) > 120
        if len(scores) != 4:
            raise ValueError("Duplicate conditions in " + case)
        print(case, *(scores[i] for i in range(4)))
        for i in range(4):
            totals[i] += scores[i]
    print("total", *totals)
    print("over 120 whitespace tokens", *over)


if __name__ == "__main__":
    report(Path(sys.argv[1]))
