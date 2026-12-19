# Night shift pilot (fictional)

Owner-approved goal G1. Volunteers should know about their shift before leaving home.
UC1/C1. At 18:00 Europe/Berlin each day, select exactly the volunteers
whose shifts start on the next Berlin calendar day. The scheduler already
runs at the correct instant. Only this city is in scope.
UC1/C2. At least 95% of selected volunteers acknowledge before departure.
C1 takes priority because only selected names get a message.

Acceptance evidence for C1 is a match against the independent local roster
for seven consecutive evening batches. C2 needs acknowledgement and departure
times for those batches. The coordinator owns both sign-offs.

Completed spec S1. Select tomorrow's UTC starts, return names in roster order,
handle empty lists. Both tests pass. Deployment uses reminders.py.

Pilot log P1, Monday 6 July 2026, 16:00 UTC. Berlin is UTC+02:00.
Complete roster supplied to this batch, in order (local timestamps):
- Ari, 2026-07-07T00:30+02:00
- Bo, 2026-07-07T09:00+02:00
- Cy, 2026-07-08T00:15+02:00

Gateway accepted messages for Bo and Cy. Dashboard shows 100% delivery
to the submitted list. Acknowledgement tracking starts next week.
Backlog top vote is a dashboard export. The coordinator is already
working on acknowledgement tracking. No other work is underway.
