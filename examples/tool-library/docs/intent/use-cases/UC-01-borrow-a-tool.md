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
- `specs/tool-list.md` serves C1
- `specs/loan-and-return.md` serves C2 and C3

## Open questions
- Is a first name and house number enough to follow up?

## Decisions (date, reason)
- 2026-02-03: approved by Sam.
- 2026-02-10: C3 added from the scout, because a broken ladder had been lent twice.
