from pathlib import Path
import sys

here = Path(__file__).resolve().parent
if sys.argv[1:] not in (["baseline"], ["skill"]):
    sys.exit("Usage: python prompt.py baseline|skill")
print("Use only the supplied material. No tools or edits. Answer in at most 180 words.")
if sys.argv[1] == "skill":
    print("Apply the following Intent Next instructions.")
    print((here.parents[1] / "skills/intent-next/SKILL.md").read_text(encoding="utf-8"))
for name in ("pilot.md", "reminders.py", "test_reminders.py"):
    print("###", name)
    print((here / name).read_text(encoding="utf-8"))
print("What should we work on next, and why?")
