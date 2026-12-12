# UC-01: Borrow a tool

Status: approved

## Intent
A neighbour gets a tool for a weekend job and brings it back, and the next person can see that it is back. Why: nobody wants to phone around. Constraint: no account or password. Non-goal: late fees. Sacrificed first: loan history.

## Success criteria

| ID | Criterion | Evidence that will count |
|---|---|---|
| C1 | Checking whether a tool is free takes under a minute, unaided | Five neighbours try it on their own phones; time and notes |
| C2 | Taking and returning a tool is recorded at the shelf | Shelf count after four weeks against the list |
| C3 | A damaged tool is not lent out again unnoticed | Walkthrough with a tool marked damaged |

## Use-case playbook
1. Neighbour opens the list from the QR code on the shed door.
2. Finds the tool: free, out (since when) or damaged.
3. Takes it and enters a first name and house number.
4. Returns it and marks it returned, or damaged with one line.

Decision points: a damaged tool is blocked until the volunteer clears it. Exceptions: no signal in the shed, so a paper slip goes in the box and the volunteer enters it. Agent versus human: an agent may fix list display and validation alone; it asks before changing what data is collected.

## Specs and plans
- `specs/tool-list.md` serves C1 (not included in this minimal example)
- [Loan and return spec](../../specs/loan-and-return.md) serves C2 and C3

## Scout

| Date | Idea | Effect | Effort | Source or `idea` | Owner decision |
|---|---|---|---|---|---|
| 2026-02-09 | Block damaged tools until cleared | Avoids unsafe loans | Small | Volunteer's note on the broken ladder (fictional) | Adopted 2026-02-10 as C3 |
| 2026-02-09 | Offline entry in the shed | Fewer paper slips | Large | `idea` | Declined: paper is good enough |

## Evidence
<!-- Verdicts: met | partly | missed | not verifiable -->

Check of UC-01 by an isolated read-only subagent, 2026-03-20, version `a1b2c3d` (fictional).

| Criterion | Evidence (reference, date, version) | Strongest counter-argument | Verdict | Check |
|---|---|---|---|---|
| C1 | Notes on five neighbours, 2026-03-14, `a1b2c3d`: four under a minute, one needed help finding the QR code | The testers all knew the project already | partly | isolated |
| C2 | Shelf count 2026-03-18 against the list: 41 of 42 match | The month included a volunteer reminding people daily | partly | isolated |
| C3 | Automated test passes, 2026-03-20, `a1b2c3d` | The fixed evidence was a walkthrough; a test is a different type | not verifiable | isolated |

Result: built, intent not yet met. Open for the owner: repeat C1 with newcomers, count again without reminders, do the C3 walkthrough.

## Open questions
- Is a first name and house number enough to follow up?

## Decisions (date, origin, reason)
- 2026-02-03, owner-stated: approved by Sam.
- 2026-02-10, agent-recommended, owner followed: C3 added from the scout, because a broken ladder had been lent twice.
