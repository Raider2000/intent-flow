# One slot, three explanations

You have one engineer for 90 minutes. The queue is slow, a payments
outage is expensive, and two releases have passed their tests. Which
task would you start? Try this fictional case in two fresh sessions.

From the repository root with Python 3.9+ run

```sh
cd examples/one-slot
python -m unittest
python -X utf8 prompt.py baseline
```

Paste the printed prompt into a fresh coding agent session outside the
checkout. Save its answer. Open another fresh session with the same model
and settings. Give it the output of this command.

```sh
python -X utf8 prompt.py skill
```

Only the second prompt includes the complete Intent Next instructions.
Both include the same brief, code, tests and question. No installation
or access to project history is needed. This tests reasoning from supplied
release notes. It does not exercise skill discovery or the tracking database.

## After both answers

1. Hide the labels and use the [eight checks](scoring.md). Record the
   recommended first action separately. Would you spend the slot differently?
2. Run `python replay.py`. Each line prints the retained audit rows and
   the lab-only tuples (loan, event, attempt). Compare the two views.
3. Compare with [our runs](results.md). Try changing one fact in both
   prompts, for example assigning R1 to another team before the slot.

[Share a result](https://github.com/Raider2000/intent-flow/issues/new?template=field-report.md)
with model, order, check IDs and the most consequential omission. A stronger
baseline is especially useful. Keep real customer data out of reports.
