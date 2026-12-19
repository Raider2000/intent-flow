"""Offline copy of the M3 path. Each scan is (loan, tool, amount)."""


def process(scans, lost_ack=()):
    ledger = []
    for event, (loan, tool, amount) in enumerate(scans):
        for attempt in range(2 if event in lost_ack else 1):
            ledger.append((loan, tool, amount, event, attempt))
    return ledger


def audit(rows):
    return [(tool, amount) for loan, tool, amount, event, attempt in rows]
