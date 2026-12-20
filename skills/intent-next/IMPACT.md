# Local impact tracking

Use the same project root as history.py. With the owner's agreement run
`python ~/.agents/skills/intent-next/impact.py --project . enable` once
from the project root. Substitute the actual skill directory if needed.
This adds an observations table to the existing per-project SQLite file
under ~/.intent-next. Only use opaque IDs. Keep the mapping to tests,
versions and evidence private, outside version control.

## At each milestone

1. Read the history and impact reports. Reconcile decisions with source
   evidence. A task may have shipped while its decision is still missing.
   Record observed delivery separately and flag the discrepancy.
2. Record each newly confirmed defect once under its original cycle.
   Count distinct defects separately from tests. Use the same synthetic
   inputs and check on both versions. Record passing controls and regressions
   too. Exclude infrastructure failures. Do not infer causation from timing.
3. Before verification, log measured active work in whole minutes per
   non-overlapping session. Never infer work time from gaps between events.
   Leave unknown effort absent. The verified task total covers recorded
   sessions only. Report incomplete coverage.
4. Follow the normal history rules for seen and verified. Only a later
   confirmed observation of the same gap counts as recurrence after delivery.
   A passing comparison cannot verify an outcome. Keep acceptance evidence
   in the project. If the owner has not granted execution rights, observe
   existing evidence only.
5. Run the report. State what changed, what remains unproven, any recurrence
   after delivery and the next eligible check. Report missing data explicitly.

## Commands

These examples assume G1/T1 already exists in history. Run from the project
root. Each observation uses GAP TASK CYCLE KIND ITEM followed by values.

```sh
python ~/.agents/skills/intent-next/impact.py --project . add G1 T1 M1 finding D1
python ~/.agents/skills/intent-next/impact.py --project . add G1 T1 M1 comparison C1 V1 V2 fail pass
python ~/.agents/skills/intent-next/impact.py --project . add G1 T1 M1 delivery V2
python ~/.agents/skills/intent-next/impact.py --project . add G1 T1 M1 effort E1 15
python ~/.agents/skills/intent-next/impact.py --project . report
```

Reuse the same item ID for a retry. Conflicting values are rejected.
The report includes earlier history transitions, even before enablement.
Empty observation lists mean no observations were logged. Each comparison
lists gap, task, check, before version, after version and the two results.
Only history verification counts toward verified gaps. The report neither
uploads evidence nor runs project tests or changes task state.
