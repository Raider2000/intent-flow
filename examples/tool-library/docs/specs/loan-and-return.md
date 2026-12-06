# Spec: Loan and return (fictional)

Serves [UC-01: Borrow a tool](../intent/use-cases/UC-01-borrow-a-tool.md) — criteria **C2** and **C3**.

## Rules

| ID | Rule | UC-01 | Automated check | Status |
|---|---|---|---|---|
| LR-01 | Checking out a `free` tool requires non-empty `first_name` and `house_number` and sets status to `out` with timestamp. | C2 | `test_checkout_records_borrower` | built & tested |
| LR-02 | Returning a tool sets status to `free`, or `damaged` with a one-line note when flagged broken. | C2, C3 | `test_return_damaged_sets_note` | built & tested |
| LR-03 | A tool in status `damaged` cannot be checked out until cleared by a volunteer action. | C3 | `test_damaged_tool_blocks_checkout` | built & tested |

## Verification note

All three rules pass automated tests on commit `a1b2c3d` (fictional). That proves the code (`built`), **not** `UC-01` `C2` or `C3`—real-world shelf accuracy and the damaged-tool walkthrough are audited separately under `UC-01` `## Evidence`.
