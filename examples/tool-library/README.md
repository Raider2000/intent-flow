# Example: a neighbourhood tool library

Everything here is fictional: the project, the people, the numbers and the evidence. It shows the 2-file document layout partway through, after one build and one Check.

Download [the interactive demo](demo.html) and open it locally to switch priorities. It shows two scripted answers. The steps below run your own agent.

## Run the selector without installing skills

From the repository root, paste this into an agent that can read local files. Give it a fresh session so it has no prior answer.

```text
Read skills/intent-flow/SKILL.md and skills/intent-next/SKILL.md.
Apply intent-next to examples/tool-library only. Use its AGENTS.md
and docs/ as the project sources. Do not read next.md or the root
README. Recommend one task and cite its evidence. Stay read-only.
```

Compare the result with [one worked answer](next.md). Then tell the agent that damaged returns take priority before reopening. Does it change its recommendation and explain why?

## Inspect the sources

1. [Pointer](AGENTS.md): how the project takes part
2. [Shared intent](docs/intent/intent.md)
3. [UC-01: Borrow a tool](docs/intent/use-cases/UC-01-borrow-a-tool.md): criteria, playbook, embedded Scout proposals, and embedded Evidence (note the `partly` and `not verifiable` verdicts even though automated tests passed)
4. [Spec: Loan and return](docs/specs/loan-and-return.md): shows how a technical spec links back to `UC-01` (`C2`, `C3`) without duplicating intent prose
