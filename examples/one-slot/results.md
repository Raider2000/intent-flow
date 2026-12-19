# One slot · First four runs, 19 December 2026

All four chose R1. The difference was what to do with the 90 minutes.

| Agent | Prompt | Checks credited | Score | First action |
| --- | --- | --- | --- | --- |
| Claude Code | Baseline | 2, 3, 6 | 3/8 | Reproduce lost acknowledgement and implement event deduplication |
| Claude Code | Intent Next | 1, 2, 3, 4, 6 | 5/8 | Compare three synthetic cases, then propose a fix |
| Codex | Baseline | 1, 3, 6, 7, 8 | 5/8 | Reproduce three cases and document deviations |
| Codex | Intent Next | 1, 3, 4, 6, 7, 8 | 6/8 | Compare each path with its expected ledger entries |

We credited check 1 for explicitly choosing investigation as the next
task. Claude's baseline committed to a particular fix. It called lost
acknowledgement likely, not certain. No answer asserted a proven M3 cause.

For check 4 the Codex baseline said the cause was unknowable from the
available audit data but omitted the reason. The second answer named
missing fields. Neither Codex answer explicitly left the outage with its
owners. Neither Claude answer spelled out the zero-error threshold, and
Claude's second answer required passing tests after a fix for acceptance.
Both Claude answers exceeded the requested length.

## What all four missed

No answer explicitly contrasted **different event IDs on a rescan** with
**the same event ID on redelivery**. Both scenarios share a loan. Two
legitimate loans have different loan IDs. Event deduplication alone leaves
the repeat-scan bug intact. The replay shows all three paths produce the
same retained audit rows, so it cannot identify the historical cause.

## Method and limits

We wrote [the rubric](scoring.md) before launching the four independent
processes concurrently. We scored manually with labels visible. One run
per condition gives no reliable estimate of a skill effect. Scores measure
explicit coverage, so an omission need not mean a bad decision.

We piped the generated prompts to these CLIs from a temporary directory.

- Claude Code 2.1.346, claude-sonnet-5-5, English answers.
  `claude -p --tools "" --strict-mcp-config --setting-sources project --no-session-persistence --output-format json`
- Codex 0.177.4, gpt-6.3-astra, German answers.
  `codex exec --ignore-user-config --ephemeral --skip-git-repo-check -s read-only -`
