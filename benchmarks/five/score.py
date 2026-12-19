"""Score a completed batch after all rubric decisions have been recorded."""
import argparse
import json
from pathlib import Path

from prompt import CASES


def report(folder, check=False):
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
    reference = json.loads(Path(__file__).with_name("reference.json").read_text("utf8"))
    if check and set(reference) != set(CASES):
        raise ValueError("Reference must cover every case")
    drops = []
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
            agent, variant = columns[col]
            if check and variant == "skill":
                expected = reference[case][agent]
                if scores[col] < expected:
                    drops.append(f"{case} {agent}: {scores[col]}/8, reference {expected}/8, missed {ids}")
            over[col] += len(answer.split()) > 120
        if len(scores) != 4:
            raise ValueError("Duplicate conditions in " + case)
        print(case, *(scores[i] for i in range(4)))
        for i in range(4):
            totals[i] += scores[i]
    print("total", *totals)
    print("over 120 whitespace tokens", *over)
    if drops:
        raise SystemExit("Review score drops:\n" + "\n".join(drops))
    if check:
        print("All skill scores meet the per-case reference.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--check", action="store_true", help="Fail on a lower skill score in any case")
    args = parser.parse_args()
    report(args.folder, args.check)
