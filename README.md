# Intent Flow

A blueprint for intent-driven development with AI coding agents.

Specs say what to build. They rarely say why, who needs it, or how you would know it worked. Intent Flow puts that on top of the specs, and asks for evidence before anyone calls it done.

## The idea

```
Use case (opens with its intent)
└── Use-case playbook   roles, steps, decision points, exceptions, what an agent decides alone
    └── Spec            what to build, or the acceptance criteria of a deliverable
        └── Plan/tasks  at code level: test-driven development
```

- **Intent ranks above spec.** When they conflict, the spec is wrong.
- **Evidence is fixed upfront.** Every success criterion names the proof that will count, before the work starts.
- **"Built" and "intent met" are reported separately.** Green tests prove code, not the use case.
- **You own the intent.** Everything an agent writes stays `proposed` until you approve it.

## Four modes

| Mode | What the agent does | When |
|---|---|---|
| Interview | Asks one question at a time until every criterion names its evidence | A new initiative or use case |
| Scout | Looks for what nobody asked about, at most five proposals | After the interview |
| Check | Judges each criterion with evidence and the strongest counter-argument, in a context that did not build the work | You want to close a use case |
| Map | Shows what each use case delivers, what is proven, what is only built, and the gaps | You ask what a project does |

## Quick start

You need Python 3 and an agent that loads skills from `~/.claude/skills` or `~/.agents/skills`.

```bash
git clone https://github.com/Raider2000/intent-flow.git
cd intent-flow
python install.py --project /path/to/your/project
```

This copies the skill to both skill folders, adds a marked pointer block to the project's `AGENTS.md`, and creates a `CLAUDE.md` that imports it if there is none. Then open the project with your agent and say: *"Let's start a new use case."*

Loading of the project pointer has been observed with the Claude Code and Antigravity command-line tools in a test project. In one temporary directory Claude Code did not load project instructions at all, so ask your agent once whether it sees the pointer. Other agents are untested.

The flow only applies where a pointer says so (or when you invoke it explicitly); the skill metadata restricts matching to pointed-to folders.

### Options

| Command | Effect |
|---|---|
| `python install.py` | Copy or update the skill only |
| `--project DIR` | Enable the flow in `DIR` |
| `--personal DIR` | Enable it for `DIR` in your own `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md` and `~/.gemini/GEMINI.md`. Use this when the folder's instruction files are shared with others |
| `--intents PATH` | Where intent documents live (default `docs/intent`) |
| `--language NAME` | Language of the intent documents (default English) |
| `--confidential` | Tell the agent to keep intents out of git, memory, shared/external knowledge bases and web queries |

`--personal` manages one folder: a second call replaces the first. Running the installer again is safe. Before it changes an instruction file it saves a copy next to it (`.bak-intent`), and it stops without writing if the block markers are damaged.

To remove it, delete the block between `<!-- INTENT:BEGIN -->` and `<!-- INTENT:END -->` and the `intent-flow` folders in both skill directories.

## What is in here

- [The method](docs/method.md), also usable without a skill-capable agent
- [A worked example](examples/tool-library/README.md), fictional
- [The skill](skill/intent-flow/SKILL.md) and its [templates](skill/intent-flow/templates)
- Tests: `python -m unittest -v`

## Confidential work

`--confidential` is an instruction to the agent, not a technical barrier. If your tools keep or index session transcripts, anything the agent reads can end up there. A local, self-hosted single-user encrypted session archive is acceptable only if you explicitly accept that scope; otherwise exclude confidential paths before working on sensitive material.

## Maturity

An early experiment, in use on a few private projects since December 2026. Nothing here is proven to improve outcomes yet, and there is no enforcement: the agent can ignore the rules. Treat it as a starting point and adapt it.

## License

[MIT](LICENSE)
