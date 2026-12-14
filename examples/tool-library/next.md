# What should the tool library do next?

This is a fictional run of `/intent-next`. The [shared intent](docs/intent/intent.md) and [borrowing case](docs/intent/use-cases/UC-01-borrow-a-tool.md) are approved. The links to I1 and I2 below are inferred from their wording. The [spec](docs/specs/loan-and-return.md) reports passing tests at `a1b2c3d`. No runnable implementation is included.

**Next — trace the one shelf mismatch (I2 → UC-01/C2 → LR-01 and LR-02).** The March 18 count matched 41 of 42 items despite daily reminders. The volunteer should compare the unmatched item with its last loan, return and paper slip. Finish with a dated discrepancy record identifying the first divergent step or the exact missing observation. This investigates an observed failure of the shared outcome before spending time on a new feature. It does not replace the four-week count.

**Alternative — repeat the doorway test (I1 → UC-01/C1).** One of five neighbours needed help finding the QR code. Have a volunteer observe five unaided attempts from the entrance and record time and assistance for each. The list spec is absent from this example. That tells us nothing about whether the UI exists. This also addresses an observed failure, but requires recruiting five people.

**Alternative — run the damaged-return walkthrough (UC-01/C3 → LR-02 and LR-03).** The volunteer marks a test item damaged, attempts checkout and records whether it stays blocked until cleared, with date and version. The recorded verdict is `not verifiable`. There is no observed checkout failure in the supplied evidence.

## When the inputs change

- If the project prioritises damaged returns before reopening, the walkthrough comes first.
- If the volunteer is already investigating the mismatch, skip that task and select the doorway test, assuming participants are available.
- If all three outcomes have current matching evidence and no other gaps remain, return no task. The declined offline feature stays declined.
