"""Fictional volunteer shift reminders. All inputs are aware datetimes."""
from datetime import timedelta, timezone


def recipients(shifts, now):
    tomorrow = now.astimezone(timezone.utc).date() + timedelta(days=1)
    return [name for name, start in shifts
            if start.astimezone(timezone.utc).date() == tomorrow]
