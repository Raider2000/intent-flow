<img src=".claude-plugin/icon.png" width="84" height="84" align="right" alt="Intent Flow">

# Intent Flow

**What should your coding agent do after the tests pass?**

Six open-source skills for Claude Code and Codex. Ask what to work on next and get a recommendation tied to the user's goal, the evidence and a concrete acceptance check.

Install in your current project with Node.js 22.20+ and Git. Choose the skills and agents in the interactive prompts.

```sh
npx skills@1.12.2 add Raider2000/intent-flow
```

[Claude Code and Codex plugins](#quick-start) · [Try without installing](#try-it-without-installing-anything) · [Five-case benchmark](benchmarks/five/README.md) · [Release notes](docs/releases/0.4.0.md)

Looking for the instructions-only directory edition? See the [Claude package](https://github.com/Raider2000/intent-flow/tree/directory-v0.4.0-r1), [OpenAI package](https://github.com/Raider2000/intent-flow/tree/directory-openai-v0.4.0) and [privacy notice](docs/privacy-directory.md). These packages omit the local Python tracker and automatic follow-up execution.

**One applications engineer. Two customers. Which visit would you recommend?**

A tool that ranks projects by forecast volume puts a million units ahead of 80,000. But the larger project has already frozen its component choice. The smaller team needs a measurement before Friday’s design review. The right ranking depends on the decision you need to make.

Intent Flow helps you tell a coding agent what outcome matters, agree on what would prove it, and choose the next task from the gaps. It works alongside your existing specs and tests. The method is plain Markdown, and the optional installer uses only the Python standard library.

[Watch the 42-second video](docs/media/Intent-Flow-Design-In.mp4) · [Try the example](#try-it-without-installing-anything) · [Install the skills](#quick-start) · [Read the method](docs/method.md) · [Share a result](https://github.com/Raider2000/intent-flow/issues/new?template=field-report.md)

**Five-minute developer challenge** · [Two green tests and a 100% dashboard](examples/green-tests/README.md). Give your agent the same decision twice, with and without Intent Next. Does its recommendation change?

**Second challenge** · [One slot, three explanations](examples/one-slot/README.md). One engineer has 90 minutes. Can your agent choose between investigating a repeat incident and shipping another fix?

## Try it without installing anything

Try this fictional case in a fresh conversation.

```text
We have one applications engineer available on Wednesday.
Our tool ranks projects by annual unit forecast. A forecasts
1,000,000 units. B forecasts 80,000. The sorting tests pass.

Our goal is to help a customer make a component choice while
it is still open. A has frozen its choice. B needs a bench
measurement before Friday’s design review.

Which visit would you recommend? What should the tool do if
B’s design status is unknown? Propose one regression test and
one question to ask after the review.
```

<details>
<summary>What the intent changes</summary>

Recommend B for the visit. Keep A in the volume forecast. The two views serve different decisions. If B’s status is unknown, ask whether the decision is still open before booking. Test that missing information triggers clarification. After the review, ask whether the customer actually used the measurement. Passing the test cannot establish that.

</details>

[Run the full skill on the customer visit](examples/customer-visit/README.md) · [B2B campaign handoff](examples/campaign/README.md) · [Neighbourhood tool library](examples/tool-library/README.md)

## The idea

```text
Use case (opens with its intent)
└── Use-case playbook   roles, steps, decision points, exceptions, agent vs. human
    └── Spec            what to build, linked to a use-case criterion
        └── Plan/tasks  at code level: test-driven development
```

- **Intent ranks above spec.** When they conflict, the spec is wrong.
- **Evidence is fixed upfront.** Every success criterion names the concrete proof that will count, before work starts.
- **"Built" and "intent met" are reported separately.** Green tests prove code, not the use case.
- **You own the intent.** Everything an agent writes stays `proposed` until you approve it—no bundled approvals or rubber-stamped defaults.

## Six skills

| Skill | Invocation | What it does | When |
|---|---|---|---|
| `intent-flow` | Passive (only where pointed to) | Core rules, 2-file layout, owner's rights, confidentiality scope | Always active in opted-in folders |
| `/intent-grill-me` | Explicit | Design-tree interview in short rounds; refuses pre-recommended defaults for Outcome, Sacrifices, and Evidence | Starting a new initiative or use case |
| `/intent-scout` | Explicit | Fresh-eyes blind-spot pass (at most 5 proposals with effect, effort, source) | After approval, or before milestones |
| `/intent-check` | Explicit | Isolated read-only subagent audits criteria against upfront evidence + strongest counter-argument | Closing a use case |
| `/intent-map` | Explicit | Live, **ephemeral** two-way view of built vs. proven status and gaps (no stale file written by default) | Asking what a project does or proves |
| [`/intent-next`](skills/intent-next/SKILL.md) | Explicit or project instruction | Select one action from current gaps and explain how to verify it | Choosing work or finishing a milestone |

## Let the project suggest what comes next

Run `/intent-next` once, or add this instruction to the project's AGENTS.md outside the managed block, within the intended project scope:

> After completing a spec or milestone, and when picking up unassigned work, read the intent-next skill directly and apply it once. Append the highest-priority ready task, its source and acceptance check, or say what blocks progress. Recommend only unless a separate project rule enables execution.

This runs inside an agent session. The project can specify priorities, permitted actions and review windows alongside the instruction. Existing installations can update the skills with `python install.py`. See the [worked example](examples/tool-library/next.md).

## Quick start

Choose one installation method to avoid duplicate skills. Use all six for workflows that reference sibling skills. Automatic project guidance needs an explicit project instruction. The optional local history and impact tools use Python 3.

### Claude Code plugin

Run these commands in a terminal, then restart Claude Code.

```sh
claude plugin marketplace add Raider2000/intent-flow
claude plugin install intent-flow@intent-flow-tools
```

In Claude Code try `/intent-flow:intent-next`. The plugin prefix applies to the other commands in this guide too. With directly installed skills use `/intent-next`.

### Codex plugin

```sh
codex plugin marketplace add https://github.com/Raider2000/intent-flow.git
codex plugin add intent-flow@intent-flow-tools
```

Start a new session and select Intent Next from the skills list. You can also ask Codex to use the Intent Next skill explicitly.

### Project-local copies or a single prompt

To install copies for both agents, run the following in a fresh project. The command accepts the install prompts automatically. Omit `-y` to review changes first.

```sh
npx skills@1.12.2 add Raider2000/intent-flow --skill '*' --agent claude-code codex --copy -y
```

To print just the Intent Next instructions without installing the skill, run `npx skills@1.12.2 use Raider2000/intent-flow@intent-next`. Paste the output and your project question into a fresh conversation.

### Python installer with project guidance

Use Python 3 to install the skills for your user and configure an existing project.

```bash
git clone https://github.com/Raider2000/intent-flow.git
cd intent-flow
python install.py --project /path/to/your/project
```

This copies all six skills to both skill folders, adds a marked pointer block to the project's `AGENTS.md`, and creates a `CLAUDE.md` that imports it if there is none. Then open the project with your agent and run `/intent-grill-me`.

Loading of the project pointer has been observed with the Claude Code and Antigravity command-line tools in a test project. In one temporary directory Claude Code did not load project instructions at all, so ask your agent once whether it sees the pointer. Other agents are untested.

The flow only applies where a pointer says so (or when you invoke a `/intent-*` command explicitly); the `intent-flow` skill metadata restricts automatic matching to pointed-to folders.

### Options

| Command | Effect |
|---|---|
| `python install.py` | Copy or update all six skills only |
| `--project DIR` | Enable the flow in `DIR` (creates `CLAUDE.md` with `@AGENTS.md` if missing) |
| `--personal DIR` | Enable it for `DIR` in your own `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md` and `~/.gemini/GEMINI.md`. Use this when the folder's instruction files are shared with others |
| `--intents PATH` | Where intent documents live (default `docs/intent`) |
| `--language NAME` | Language of the intent documents (default English) |
| `--confidential` | Tell the agent to keep intents out of git, memory, shared/external knowledge bases and web queries |

`--personal` manages one folder: a second call replaces the first. Running the installer again is safe and prunes stale files inside updated `intent-*` skill folders without touching other skills. Inside git repos (`--project` with `.git`), it edits `AGENTS.md` cleanly without leaving untracked `.bak-intent` clutter; elsewhere it saves a `.bak-intent` backup first. It stops without writing if block markers are damaged.

To remove it, delete the block between `<!-- INTENT:BEGIN -->` and `<!-- INTENT:END -->` and the `intent-*` folders in both skill directories.

## Works with your existing stack

Intent Flow has zero external dependencies and composes cleanly above [mattpocock/skills](docs/integrations.md#with-mattpocockskills), [superpowers](docs/integrations.md#with-superpowers), Spec Kit / AWS Kiro / OpenSpec, or non-software work. See [Integrations](docs/integrations.md).

## What is in here

- [The method](docs/method.md), also usable without a skill-capable agent
- [Integrations](docs/integrations.md) (3-axis verification with `mattpocock/skills`, `superpowers`, SDD tools)
- [A worked example](examples/tool-library/README.md), fictional (including a linked spec, Scout proposals, and a `partly` Check)
- [The skills](skills/) and [templates](skills/intent-flow/templates)
- Plugin manifest: [.claude-plugin/plugin.json](.claude-plugin/plugin.json)
- Tests: `python -m unittest -v`
- With both CLIs on PATH, run `python tools/check_distribution.py` to install into temporary profiles and compare the installed files. Add `--remote` to check GitHub's default branch against this checkout. Use `--codex PATH` for a standalone Codex binary.
- For Intent Next changes, run the [five-case regression benchmark](benchmarks/five/README.md#regression-check). The offline tests exercise the harness. A fresh model comparison requires separate CLI runs and grading.

## Confidential work

`--confidential` is an instruction to the agent, not a technical barrier. If your tools keep or index session transcripts, anything the agent reads can end up there. A local, self-hosted single-user encrypted session archive is acceptable only if you explicitly accept that scope; otherwise exclude confidential paths before working on sensitive material.

## Maturity

An early experiment, in use on a few private projects since December 2026. Nothing here is proven to improve outcomes yet, and there is no enforcement unless a project adds its own doc check: the agent can ignore the rules. Treat it as a starting point and adapt it.

## License

[MIT](LICENSE)

## Follow a recommendation across milestones

To opt in, add this line beside the project instruction above:

> Enable local tracking for intent-next. Record decisions and delivery when they happen. Recheck active gaps at each completed milestone.

History stays in a per-project SQLite file under `~/.intent-next/`, keyed by the absolute project path. It is local to this user and machine. Moving a checkout starts a separate history. Keep IDs opaque and use project documents for the underlying evidence. Two distinct milestones with the same unresolved gap trigger a review of the cause. Verification resets the count.

For example, from a project root using the installed skill:

```sh
python ~/.agents/skills/intent-next/history.py --project . suggested UC-01/C2.1 T01 M01
python ~/.agents/skills/intent-next/history.py --project . accepted UC-01/C2.1 T01 M01
python ~/.agents/skills/intent-next/history.py --project . seen UC-01/C2.1 T01 M02
python ~/.agents/skills/intent-next/history.py --project . report
```

In this example the task remains `accepted`. The report shows two distinct milestones, `last_observed_cycle: M02` and `recurring: true`. The `updated` timestamp tracks the task decision or delivery state. Closed tasks retain the gap counts at closure. Verification starts a fresh count for the gap.

For projects already tracking recommendations, [local impact tracking](skills/intent-next/IMPACT.md) adds per-milestone findings, before/after checks, observed delivery, recurrence and recorded effort. Enable it separately for each project.

To allow a narrow class of autonomous work, add an explicit instruction such as the following:

> On free task selection, intent-next may start one owner-accepted local documentation correction with a link check. All other tasks require a separate assignment.

The [execution rules](skills/intent-next/SKILL.md) require approved scope, a current acceptance decision and a check. A milestone report alone cannot start a chain of tasks.
