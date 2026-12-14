# UC-01 · Hand a demo request to sales

Status: approved

## Success criteria

| ID | Criterion | Evidence |
|---|---|---|
| C1 | Every valid request has a sales owner within 60 minutes (I1) | CRM timestamp comparison for 120 consecutive requests |
| C2 | A visitor may omit region | Form validation test and persisted requests without region |

## Use-case playbook

A visitor submits a request. The form saves it and sends a receipt. The router assigns sales ownership. Sales operations handles overdue requests. Engineering can propose tests and code changes. Only sales can reassign real requests.

## Evidence

| Criterion | Source | Verdict |
|---|---|---|
| C1 | Batch A, build 17, [routing evidence](../../routing.md), 72 of 120 in time | missed |
| C2 | Batch A, build 17, [F1](../../form-spec.md) and 48 persisted blank regions | met |

The next batch has not been measured.
