---
name: intent-next
description: Select the next bounded task from live intent, use cases, implementation and outcome evidence. Recommend by default. Track and execute only within explicit project policy.
disable-model-invocation: true
---

# Choose the next task

Run on request. For automatic selection, the project must explicitly instruct the agent to read this file after a milestone or when choosing work. Follow intent-flow scope, confidentiality and owner rights. Default to read-only recommendations. Only explicit project instructions enable local tracking or bounded execution below.

## Reconstruct coverage

1. Read the shared outcome, constraints, priorities, sacrifices and non-goals. Follow project pointers, translated headings and local criterion IDs. Use the live sources described in intent-map, including legacy evidence. Ignore saved maps as authority.
2. Trace every shared criterion through all relevant use cases to individual criteria, spec rules, delivered behaviour and evidence. Also trace completed specs backwards. Check code, tests, operational records or actual deliverables against the rules, including exceptions. Cite paths and IDs or versions. A draft can have shipped code. A completed spec can cover only one part of a criterion. Label inferred links and unavailable sources. An absent link alone proves no implementation gap.
3. Compare the latest applicable recorded verdict with the agreed evidence and current behaviour. Flag changed behaviour, conflicting records or missing provenance for recheck. Keep the historical verdict intact. A passing test counts only for the claim it exercises. Do not assign new verdicts.
4. Check current work, dependencies, previous suggestions, rejected ideas and decisions. Merge duplicate work across criteria. Skip work already underway, deferred until a future date or rejected unless new facts change the decision. Respect the playbook's human responsibilities.

## Generate candidates

- Shared outcome with no covering use case, conflicting scope, unapproved parent or use case, or a regression in a closed case â†’ propose a specific owner decision. Respect explicitly standalone cases. Never silently reopen or expand scope.
- Approved criterion with a confirmed uncovered step â†’ propose the smallest spec change or implementation slice, with an observable acceptance check. If coverage is uncertain, inspect the missing source first.
- Built but unproven â†’ collect the agreed evidence or request an independent /intent-check when evidence is ready. State who can do it and when. If waiting for a measurement window, give the next eligible date or condition.
- Partial or missed outcome â†’ target the observed failure. If its cause is unknown, propose a discriminating experiment before a fix.
- Unlinked deliverable â†’ verify its purpose before proposing a link or retirement. Optional improvements must name the outcome they could improve and how to measure it. Route new scope to /intent-scout.

## Select one task

Apply explicit project priorities and constraints first. Separate blocked work and owner decisions from executable work. Among ready tasks prefer observed harm or failed outcomes, then confirmed missing behaviour, then evidence gaps, then optional improvements. Break ties by dependencies unlocked, smaller reversible effort, then criterion ID. Explain any override. Never manufacture work to fill a quota.

Return one **Next** and at most two alternatives. For each give the intent â†’ UC/criterion â†’ source chain, built vs proven, concrete action, actor, acceptance check and reason for its rank. Mention material blockers or uninspected areas. If nothing is ready, say so and give the next trigger if known. In automatic mode append only the winner and material blockers to the completion report. Do not create tickets, approve, close, schedule or start a second task. Follow the limits below. Recompute from live sources on the next trigger.

### When several causes fit the same observation

Make the next task a bounded investigation. Trace each plausible path through the implementation. Show which information the recorded evidence lost and what therefore remains unknown. Give a compact comparison for the investigator:

- For each competing cause, predict specific field values or relationships that would distinguish it from the others. Naming fields alone is insufficient.
- Include a valid lookalike as a control. State the correct result for each case, including what a future fix must preserve.
- Define success for this investigation as reproducing and distinguishing the paths within the allowed environment. Leave remediation for a later decision. Reproduction alone cannot identify a past incident.

### Before answering

Count distinct milestones from the first confirmed observation through the latest since verification, including the original occurrence. Check the count against the source IDs. Distinguish disputed reports from confirmed failures. Do not invent tracking IDs when tracking is off.

Respect the word budget. Use short lines for priority and material exclusions (especially work already owned by others), action, immediate check and outcome acceptance. Drop optional alternatives and process commentary first. Preserve the agreed decision maker, exact population qualifiers, observation window and pass threshold wherever specified. Never invent missing terms.

## Local tracking (project opt-in)

After a handoff, check whether the milestone recommendation is still pending. Reconcile `started` tasks with actual work before retrying and look for the agreed outcome evidence on `implemented` tasks. Compare `last_observed_cycle` with the current milestone to avoid duplicate observations. It tracks the gap across remedies. Closed rows preserve counts at closure. Use `log` to distinguish a missing observation from a missing decision.

When instructed to track locally, run `python "<this skill directory>/history.py" --project "<absolute project root>" report` first. Use the same root every time. For each event replace `report` with `EVENT GAP TASK CYCLE`. Use opaque IDs only. Never pass descriptions, names, data or secrets. Use the same gap ID for the same unmet criterion and failure mode (e.g. UC-01/C2.1), a stable task ID (T01) for one remedy and a milestone ID (M01 or a completed spec revision). Use `log` for dated transitions. Report the task ID with the recommendation.

- Record a new winner as `suggested`. Record `accepted` or `rejected` only from an explicit owner decision about that task. When the owner responds, reconcile the decision before ranking. Never infer acceptance from silence or approval of a use case.
- Record `started` at actual start, `implemented` after the acceptance check for delivery, and `verified` only with matching recorded outcome evidence. Use `withdrawn` for a superseded task. Keep rejected remedies out of selection. A materially different remedy gets a new ID under the same gap.
- On each completed development milestone recheck all active gaps. Record `seen` only for confirmed persistent gaps. Repeated prompts, time passing and unrelated commits do not create cycles. For two or more distinct cycles since verification, flag recurrence, state the count and investigate the cause or propose a different approach before repeating work. Prefer recurring gaps among otherwise equal candidates. Do not inflate counts for several remedies in one cycle.
- If the history is unavailable, ambiguous or conflicts with current evidence, report the discrepancy and recommend only. Local history never overrides the owner's decisions or the project's evidence.

For projects tracking locally, check `impact.py --project ROOT status` with Python alongside the history report. Only if enabled, follow [IMPACT.md](IMPACT.md) at each milestone and before verification. Observations never change decisions or permissions.

## Bounded execution (separate project opt-in)

Default is recommend only. Execute at most one task on an explicitly enabled trigger when **all** conditions hold: the exact recommendation is accepted and still ready, the applicable intent and use case are approved, the project explicitly allows this type of reversible local work, the acceptance check is defined, and there is no conflicting work or missing authority. A request for suggestions, review or status alone never triggers work. Recheck these conditions immediately before starting.

Exclude production changes, sensitive data access, external communication, financial actions, credential changes, destructive actions, publication and changes to intent, evidence verdicts or approvals. If uncertain, stop at the recommendation. Record the start, perform the smallest allowed change, run the check and report the result separately from outcome evidence. On failure report the blocker and leave the task unimplemented. Never recursively trigger another execution from this run. Separate explicit user assignments follow their own project rules.
