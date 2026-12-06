# The method

## Why

Agents build quickly from specs. A growing project then collects specs faster than anyone can keep in their head, and "all tests pass" starts to stand in for "this does what I needed". The method keeps the reason visible and makes success something you can check.

## Layers

- **Use case**: one thing someone needs done, opening with its intent: outcome, why, constraints, non-goals, and what you would sacrifice first.
- **Use-case playbook**: how it runs from end to end: roles, steps, decision points, exceptions, and what an agent may decide alone.
- **Spec**: what to build to serve a criterion. Without code, the acceptance criteria of a deliverable.
- **Plan and tasks**: how to build it.

Several use cases that belong together get one shared intent above them.

## Success criteria

Each criterion has an ID and names, before any work starts, the evidence that will count. "Users like it" is not a criterion. "Three of five testers complete a booking without help; session notes" is.

## The loop

1. **Interview.** One question at a time: who needs which outcome, why now, success criteria, evidence, constraints, non-goals, what is sacrificed first. For existing projects, draft from existing material first and mark every unsupported line as a proposal.
2. **Scout.** Look again for what nobody asked about. At most five ideas, each with effect, effort and source. The intent changes only when the owner adopts one.
3. **Build.** Every spec or major deliverable names the use case and criterion it serves.
4. **Check.** Someone who did not build the work records, per criterion, the evidence, the strongest counter-argument and a verdict: `met`, `partly`, `missed` or `not verifiable`. At most three rounds; then the owner decides.
5. **Map.** At any time: what does each use case deliver, what is proven, what is only built, which criteria have no spec and which specs have no use case.

## Who decides

Only the owner approves an intent, changes it, drops a criterion or closes a use case, each with date and reason. Statuses are `proposed`, `approved` and `closed`.

## Without a skill-capable agent

Copy the [templates](../skill/intent-flow/templates) into `docs/intent/` and paste the [skill text](../skill/intent-flow/SKILL.md) into your assistant's instructions. The rules are plain prose. For the Check, start a fresh conversation or ask a colleague.

## Limits

Nothing enforces the flow. It costs interview time up front, which is wasted on throwaway work. Documents nobody reads and evidence nobody opens are the failure to watch for.
