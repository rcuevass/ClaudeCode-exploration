"""Tests for business_days."""

from datetime import date, timedelta

import pytest

from business_days import business_days

# 2026-11-02 is a Monday; anchoring tests to a known weekday keeps the
# expected counts easy to check by hand.
MONDAY = date(2026, 11, 2)


def brute_force(start: date, end: date) -> int:
    """Count weekdays one day at a time, as a reference implementation."""
    return sum(
        (start + timedelta(days=i)).weekday() < 5 for i in range((end - start).days)
    )


def test_empty_range():
    assert business_days(MONDAY, MONDAY) == 0


def test_one_full_week():
    assert business_days(MONDAY, MONDAY + timedelta(days=7)) == 5


def test_weekend_only():
    saturday = MONDAY + timedelta(days=5)
    assert business_days(saturday, saturday + timedelta(days=2)) == 0


def test_range_spanning_a_weekend():
    thursday = MONDAY + timedelta(days=3)
    # Thu, Fri, (Sat, Sun), Mon, Tue -> 4 weekdays.
    assert business_days(thursday, thursday + timedelta(days=6)) == 4


@pytest.mark.parametrize("start_offset", range(7))
@pytest.mark.parametrize("length", [1, 6, 8, 13, 100, 365])
def test_matches_brute_force(start_offset, length):
    # Every start weekday is covered, so the leftover-day shortcut is checked
    # for all alignments, not only ranges that begin on a Monday.
    start = MONDAY + timedelta(days=start_offset)
    end = start + timedelta(days=length)
    assert business_days(start, end) == brute_force(start, end)


def test_reversed_dates_raise():
    with pytest.raises(ValueError):
        business_days(MONDAY + timedelta(days=1), MONDAY)
