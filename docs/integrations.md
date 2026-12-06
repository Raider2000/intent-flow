# Integrations

Intent Flow does not replace your spec, planning, or TDD tools. It sits **above** them as the outcome and evidence layer:

```text
Axis 1: Standards  (linters, style, code smells)
Axis 2: Spec       (tests, code-review vs. spec)
Axis 3: Intent     (/intent-check: real-world evidence vs. upfront criteria)
```

Green tests prove code. A spec review proves you built what the spec asked for. `/intent-check` proves whether the user's actual problem was solved.

---

## With `mattpocock/skills`

Matt Pocock's workflow turns ideas into shipped, spec-reviewed code (`/grill-with-docs` → `/to-spec` → `/to-tickets` → `/implement` + `/code-review` → `/retro`). Intent Flow adds the outcome frame before `/to-spec` and the 3rd review axis after `/code-review`:

```text
/intent-grill-me          Define who, why, sacrifices, and upfront evidence (no "yes" defaults)
  └─ /intent-scout     Spot up to 5 missed risks or assumptions
       └─ /to-spec     Translate the approved use case into a technical spec (linked to UC-nn + C-id)
            └─ /to-tickets → /implement (/tdd) → /code-review (Standards + Spec)
                 └─ /intent-check   Isolated read-only audit against upfront evidence (Outcome)
                      └─ /retro     Improve the repo environment from what broke
```

**Why not just `/grill-me`?** `/grill-me` deliberately pushes recommended answers phrased so *"yes"* accepts them—great for technical architecture, dangerous for intent where agent suggestions turn into rubber-stamped goals. `/intent-grill-me` uses the same design-tree rounds for facts, but refuses pre-recommended defaults for **Outcome**, **Sacrificed first**, and **Evidence**.

**Bonus:** When terminology gets confusing mid-flow, use `/wait-what` (if installed) to unpack jargon before locking criteria.

---

## With `superpowers`

`superpowers:brainstorming` focuses on how to design and build a feature; `/intent-grill-me` focuses on why it exists, what gets cut first, and what real-world proof counts.

```text
/intent-grill-me                      Set outcome, constraints, sacrifices, upfront evidence
  └─ superpowers:brainstorming     Explore technical approaches within the approved intent
       └─ superpowers:writing-plans → subagent-driven-development (TDD)
            └─ /intent-check       Audit the finished result against upfront evidence
```

Keep technical implementation details out of `UC-<nn>.md`—put them in the design/spec doc and link it back to the use-case criteria.

---

## With Spec Kit, AWS Kiro, or OpenSpec

All three tools anchor code generation to technical specs (`requirements.md` / delta specs / `tasks.md`). None of them prevents building a well-specified solution to the wrong problem, or conflating green tests with user outcomes:

1. Run `/intent-grill-me` (and optionally `/intent-scout`) before generating your spec (`specify` / `requirements.md` / proposal).
2. Cite the `UC-<nn>` and criterion ID at the top of your spec or proposal.
3. After implementation and tests pass, run `/intent-check` once real usage or operational evidence exists—keep `"built"` and `"intent met"` separate until then.

---

## Without Code Specs (Strategy, Ops, Process Work)

When there is no codebase or technical spec, `UC-<nn>-<name>.md` is the top-level acceptance contract:

1. `/intent-grill-me` defines the deliverable's criteria, upfront acceptance check, playbook (roles, decision points, agent vs. human), and what is sacrificed first.
2. `/intent-scout` surfaces blind spots (missing stakeholders, unverified baselines, scope overlap).
3. Produce the deliverable (deck, policy, rollout, analysis).
4. `/intent-check` audits the deliverable and real-world outcome in an isolated read-only context before closing.
