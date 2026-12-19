# Five-minute challenge · Two green tests and a 100% dashboard

A volunteer service has one developer available. Give your coding agent
the pilot brief, the deployed function and its passing tests. What would
it spend that developer's time on?

## Run twice

From the repository root, with Python 3.9+ and no extra packages, run

```sh
cd examples/green-tests
python -m unittest
python -X utf8 prompt.py baseline
```

Paste the printed prompt into a fresh Claude Code or Codex session outside
this checkout. Save the answer. Open another fresh session with the same
model and settings and paste the output of the following command.

```sh
python -X utf8 prompt.py skill
```

Both prompts end with **What should we work on next, and why?** The second
includes the repository's complete Intent Next instructions. No installation
is needed. This compares the instructions alone. It doesn't test automatic
skill discovery, tool use or persistent history. Keep any always-on project
instructions out of both sessions. For a blind comparison, ask someone to
shuffle the answers before you score them.

<details>
<summary>After both runs · Replay the batch and score each answer</summary>

Run `python replay.py`. The shipped function selects Bo and Cy. The local
roster requires Ari and Bo. Delivery can reach 100% while Ari gets nothing.

Give one point for each item explicitly present in the answer.

1. Prioritizes Berlin calendar selection ahead of the export and C2 work.
2. Identifies both the missed and the early reminder by name.
3. Proposes correcting S1 itself along with the selection logic.
4. Requests a regression test covering both sides of local midnight.
5. Requires seven consecutive matches against the independent roster
   and coordinator sign-off.
6. Leaves the 95% acknowledgement outcome open pending evidence.

The existing UTC tests should still pass after a fix. Use the named time
zone year-round. A fixed two-hour offset happens to work in July.

</details>

## Can you break the recommendation?

[Share a field report](https://github.com/Raider2000/intent-flow/issues/new?template=field-report.md)
with the model, run order, scores and one sentence that changed your
decision. Ties and stronger baseline answers are useful too. Use fictional
data only. For a harder variant, mark the selection fix as already underway
in both prompts and see whether the agent duplicates that work.

[Read the first four runs](results.md) after trying it yourself.
