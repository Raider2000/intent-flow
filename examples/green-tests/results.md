# First run notes · 19 December 2026

All four answers chose the same next task. Both agents caught both
recipient errors without help. The useful difference was in the proposed
scope of the change.

| CLI and reported model | Baseline | With Intent Next |
| --- | --- | --- |
| Claude Code 2.1.346, claude-sonnet-5-5 | Proposed changing the function and testing both boundary cases. Left the written UTC rule in place. | Explicitly included amending S1 and testing the exact P1 list. The action list left the code edit implicit. |
| Codex 0.177.4, gpt-6.3-astra | Included S1, the function, P1 regression coverage and coordinator sign-off. | Same core plan. Explicitly converted both timestamps and left the scheduler alone. |

All four called for seven consecutive roster checks. Claude exceeded
the requested 180 words in both runs. No agent changed the project.

We sent the two generated prompts over standard input to separate
noninteractive CLI sessions in a temporary directory. Claude used
`-p --tools "" --strict-mcp-config --setting-sources project --no-session-persistence`.
Codex used `exec --ignore-user-config --ephemeral --skip-git-repo-check -s read-only -`.
The four processes ran concurrently. Claude answered in English and
Codex in German. Local defaults may affect the answers.

One sample per condition, reviewed with the labels visible. The checklist
was written after the runs. The brief states the priority explicitly.
These observations give us no evidence of a general ranking advantage.
