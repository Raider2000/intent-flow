# Who owns the next demo request?

A fictional B2B launch. All numbers, logs, roles and approvals are illustrative. [Download the interactive walkthrough](demo.html) and open it locally, or run the actual skill below.

## Run with your coding agent

Start a fresh session at the repository root. Paste this prompt.

```text
Read skills/intent-flow/SKILL.md and skills/intent-next/SKILL.md.
Work read-only inside examples/campaign. First inspect only
docs/form-spec.md and explain what can be signed off.
Then apply intent-next using docs/intent/ and docs/routing.md.
Pick one task, show the smallest failing test and distinguish a
passing fix from a proven outcome. Do not edit files or contact leads.
```

Try a second run with the routing log withheld. The timestamps still show a missed target. Without the skip reason, the agent should investigate the routing decision before assuming a cause.

[Intent](docs/intent/intent.md) · [Use case](docs/intent/use-cases/UC-01-handoff.md) · [Form spec](docs/form-spec.md) · [Routing evidence](docs/routing.md)
