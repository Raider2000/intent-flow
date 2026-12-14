# The method

## Where it fits

Any work with an outcome someone cares about: software, helper scripts, team or organisational tasks, private projects, professional deliverables. Without code the use case is the acceptance contract; with code it sits above the specs.

## Why

Agents build quickly from specs. A growing project then collects specs faster than anyone can keep in their head, and "all tests pass" starts to stand in for "this does what I needed". Intent Flow keeps the reason visible and separates three levels of verification:

1. **Standards:** code style, linters, type checks, smells.
2. **Spec:** automated tests and spec reviews verify what was built against the specification.
3. **Intent:** real-world evidence verifies whether the user's outcome was actually met.

## Layers

- **Use case (`UC-<nn>-<name>.md`)**: one thing someone needs done, opening with its intent (outcome, why, constraints, non-goals, what you would sacrifice first), success criteria with upfront evidence, a playbook link, spec links, embedded `## Scout` ideas, and embedded `## Evidence` verdicts.
- **Use-case playbook**: how it runs from end to end—roles, steps, decision points, exceptions, and what an agent may decide alone. In software repos, link existing workflow docs instead of duplicating them.
- **Spec**: what to build to serve a criterion. Detailed formulas, schemas, and edge cases live here, not in the use case. Without code, the use-case criteria act as the deliverable's acceptance contract.
- **Plan and tasks**: how to build it (TDD at code level).

Several use cases that belong together can share one `intent.md` above them. For a single-use-case project, `UC-01` alone is enough.

## Success criteria

Each criterion has an ID and names, before any work starts, the concrete evidence that will count. "Users like it" or "occasional review" is not a criterion. "Three of five testers complete a booking without help; session notes" is.

## The loop

1. **Grill (`/intent-grill-me`).** Explore existing project material first (facts are the agent's job). Then work the decision tree in short rounds: who needs which outcome, why now, success criteria, upfront evidence, constraints, non-goals, what is sacrificed first. Never rubber-stamp Outcome, Sacrificed first, or Evidence with pre-recommended "yes" defaults, and never bundle approval with scouting or building.
2. **Scout (`/intent-scout`).** Fresh eyes on an approved intent/use case: at most five proposals, each with effect, effort, and source or `idea`. Stored in the use case's `## Scout` table; the intent changes only when the owner adopts an item.
3. **Build.** Every spec or major deliverable names the use case and criterion it serves. Report "built" and "intent met" separately when work finishes.
4. **Check (`/intent-check`).** Runs in an isolated read-only subagent (or a fresh session; otherwise explicitly labelled `self-check`) that did not build the work and does not receive the builder's narrative. Records per criterion in `## Evidence`: concrete evidence reference with date and version, the strongest counter-argument, and a verdict (`met`, `partly`, `missed`, `not verifiable`). At most three rounds; then the owner decides.
5. **Map (`/intent-map`).** Ephemeral by default (printed in chat, not saved as a file that rots): scans actual files and recorded verdicts to show what each use case delivers, what is built vs. proven, and two-way gaps (criteria without a spec/evidence, specs without a use case).
6. **Select (`/intent-next`).** Trace outcomes through completed specs to actual behaviour and evidence. Recommend one ready task with a check, then reassess after the next milestone. See the [selection rules](../skills/intent-next/SKILL.md).

## Who decides

Only the owner approves an intent, changes it, drops a criterion, or closes a use case. Statuses are `proposed`, `approved`, and `closed`. Date and reason are logged for approvals, scope/criterion changes, and rejections (not forced on routine micro-choices).

## Without a skill-capable agent

Copy the [templates](../skills/intent-flow/templates) into `docs/intent/` and paste the [core skill text](../skills/intent-flow/SKILL.md) into your assistant's instructions. The rules are plain prose. For `/intent-check`, start a fresh conversation without the builder's summary, or ask a colleague.

## Limits

Nothing enforces the flow mechanically unless your project adds a doc check (for example, requiring new specs to link a use case). It costs grill time up front, which is wasted on throwaway work. Documents nobody reads, rubber-stamped approvals, and evidence nobody checks are the failure modes to watch for.
