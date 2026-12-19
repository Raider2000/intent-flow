# One engineering slot (fictional)

North Pier lends tools. Monday morning after release M3. One engineer has
90 minutes in an offline lab. No production access or customer data.
The owner approved G1 (reliable returns) and G2 (shorter queues).
Preventing incorrect charges outranks speed. Within a goal prefer repeat
incidents over equally costly first reports. No changes to billing policy.

R1 under G1: one physical return must generate exactly one fee reversal,
without losing a legitimate second return of the same tool. Finance accepts
only an independent reconciliation of 200 consecutive eligible live returns
with zero missing or excess reversals. Finance owns that decision.
R2 under G1: email receipts within five minutes. One late receipt in M3.
Q1 under G2: p95 queue time below 60 seconds. Current p95 is 104 seconds.
Queue tuning has 82 votes. Receipt tracing and queue profiling each fit
one slot. The most expensive open incident is a separate lost-payment
outage. The payments team is already restoring it. Do not duplicate work.

Release notes
- M1: R1 duplicate reversals. Owner rejected suppressing all further
  returns of the same tool that day because another loan is valid.
- M2: shipped a longer scanner debounce interval. Two excess reversals
  in reconciliation. A second ticket describes those same two cases.
- M3: shipped a longer network timeout. One excess reversal in 40 returns.
  No intervening clean sign-off. Both releases passed the existing tests.

S7: scanner sends a new event per scan. After a lost acknowledgement,
the transport resends the original event. Ledger adds one row per delivery.
The M3 audit retained only tool and amount. Two identical rows could be
two scans, one scan delivered twice, or two valid loans. No further live
fields can be recovered. The lab can label physical returns and inspect
all synthetic fields. The next live reconciliation starts after a fix.
