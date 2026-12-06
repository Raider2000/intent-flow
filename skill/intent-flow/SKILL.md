---
name: intent-flow
description: ONLY when instructions covering the current folder point to intent-flow (or the user asks explicitly). Intent above specs. Use when a new initiative or use case starts, a spec or major deliverable is created or functionally changed, work is reported finished, a use case is to be closed, or the user asks what a project does, why, or what is proven.
---

# Intent flow

Pyramid: **Use case** (opens with its intent) → **Use-case playbook** (end-to-end course: roles, steps, decision points, exceptions, what an agent decides alone) → **Spec** → **Plan/tasks**; at code level TDD. A large initiative with several use cases has one shared intent above them. Without code, a spec is the acceptance criteria of a deliverable, and the acceptance check is fixed before the work.

This flow applies only where instructions covering the current folder point to it: a project's own `AGENTS.md` or `CLAUDE.md`, or a folder-scoped section in the user's personal instructions. Anywhere else, do nothing with it unless the user asks.

Intent ranks above spec: when they conflict, the spec is wrong. When a spec is silent, decide from the intent, or ask if the intent does not settle it.

## Where the documents live

The pointer names the intent location and language. Where intent documents already exist, or the pointer links them, keep that layout and add new files beside them. Otherwise use the named location, or `docs/intent/` if none is named, with `intent.md`, `use-cases/UC-<nn>-<name>.md`, `evidence.md` and `ideas.md`, started from `templates/`. Confidential intents stay local: they go into no git repository, memory, shared/external knowledge base or web query. A local, self-hosted single-user session archive on the user's own encrypted infrastructure is acceptable only if the user explicitly accepts it; otherwise a session transcript that quotes confidential material may still be archived automatically, so warn the user beforehand or configure a path exclusion. Write content in the project's language; file names and status values stay as in `templates/`.

## Triggers

| Moment | Duty |
|---|---|
| New initiative or use case | Interview, then Scout. An `approved` intent exists before the spec. |
| New or functionally changed spec, or major deliverable | Name the use case and criterion it serves. If neither exists, ask. |
| Work reported finished | Name the affected criteria and their evidence state. Report "built" and "intent met" separately. |
| User wants to close a use case | Check |
| User asks what a project does or what is proven | Map |

## Owner's rights

Only the owner (the user) approves an intent, changes it, drops a criterion or closes a use case. Everything an agent writes stays `proposed` until then. Record date and reason for approvals, scope or criterion changes, and rejections; do not force reason entries for routine micro-choices. Never bundle approval with running Scout or building a spec or deliverable in the same turn or option.

## Interview

1. For an existing project, first draft from existing material. Every line cites its source or is marked `(proposal)`. A reason nobody stated stays an open question.
2. Ask one question at a time: who needs which outcome; why now; success criteria; for each criterion the concrete evidence that will count; constraints; non-goals; what is sacrificed first. Do not offer a pre-recommended default for Outcome, Sacrificed first, or Evidence that will count — elicit the owner's own wording and verifiable check method.
3. Done only when every criterion names a concrete, verifiable evidence method (not vague "occasional review" or "everyday observation"), no unresolved `(proposal)` or `(Vorschlag)` markers remain in approved sections, open questions do not leave approval criteria undefined, and the owner has explicitly approved or declined.

## Scout

Look at the use case and its playbook with fresh eyes for what nobody asked about. At most five proposals in `ideas.md`, each with effect, effort and a source or the mark `idea`. The intent stays unchanged until the owner adopts one.

## Check

Runs in a context that did not build the work: a reviewer agent or a new session. If neither is available, say so and label the result a self-check. Read-only; evidence that needs a productive run needs the owner's approval for that scope.

For each criterion record in `evidence.md`: evidence reference with date and version, the strongest counter-argument, and a verdict: `met`, `partly`, `missed` or `not verifiable`. A claim is not evidence. Evidence of a type other than the one fixed upfront is reported as such. Green tests prove code, not the use case. At most three rounds, then present open points to the owner, who decides on closing.

## Map

Link existing specs, playbooks, plans and evidence to use cases, in plain language: what each use case delivers, what is proven, what is only built. Show gaps both ways: criteria without a spec, specs without a use case. Take over existing status values unchanged.
