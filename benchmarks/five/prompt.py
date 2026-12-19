from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parent
CASES = {c["id"]: c for c in json.loads((ROOT / "cases.json").read_text("utf8"))}
SKILL = ROOT.parents[1] / "skills/intent-next/SKILL.md"


def prompt(case, variant):
    if variant not in ("baseline", "skill"):
        raise ValueError(variant)
    parts = ["Use only this fictional brief. No tools or edits. Answer in English in at most 120 words."]
    if variant == "skill":
        parts.extend(["Apply these instructions.", SKILL.read_text("utf8")])
    parts.extend([CASES[case]["brief"], "What should we work on next, and why?"])
    return "\n\n".join(parts)


if __name__ == "__main__":
    print(prompt(*sys.argv[1:]))
