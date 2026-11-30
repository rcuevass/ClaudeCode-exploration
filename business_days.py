"""Count business days (Monday-Friday) between two dates."""

import sys
from datetime import date, timedelta


def business_days(start: date, end: date) -> int:
    """Return the number of weekdays in the half-open range [start, end).

    Args:
        start: First day of the range, included.
        end: Day after the last day of the range, excluded.

    Returns:
        The number of Mondays through Fridays in the range.

    Raises:
        ValueError: If end is before start.
    """
    if end < start:
        raise ValueError(f"end ({end}) is before start ({start})")

    # The end date is excluded, like range(), so that consecutive ranges
    # (e.g. one per sprint) never count the shared boundary day twice.
    total_days = (end - start).days

    # Every full week has exactly five weekdays, so count those arithmetically
    # and only walk the leftover days; this stays fast for multi-year ranges.
    # Walking the leftovers from start (not from the end of the full weeks) is
    # safe because weekdays repeat every 7 days.
    full_weeks, leftover = divmod(total_days, 7)
    count = full_weeks * 5
    for offset in range(leftover):
        if (start + timedelta(days=offset)).weekday() < 5:
            count += 1

    # TODO: Subtract public holidays; skipped for now because they vary by
    # country and would need an external calendar.
    return count


if __name__ == "__main__":
    first, last = (date.fromisoformat(arg) for arg in sys.argv[1:3])
    print(business_days(first, last))
