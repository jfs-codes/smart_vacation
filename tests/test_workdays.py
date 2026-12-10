from datetime import date

from smart_vacation.workdays import days_in_stretch, days_not_working, weekends


def test_weekends_has_two_days_per_week():
    days = weekends(2027)
    assert date(2027, 1, 2) in days  # Saturday
    assert date(2027, 1, 3) in days  # Sunday
    assert date(2027, 1, 4) not in days  # Monday


def test_days_in_stretch_includes_first_and_last():
    days = days_in_stretch(date(2027, 3, 1), date(2027, 3, 3))
    assert days == {date(2027, 3, 1), date(2027, 3, 2), date(2027, 3, 3)}


def test_days_not_working_gives_the_gaps():
    work = {date(2027, 3, 1), date(2027, 3, 2), date(2027, 3, 5)}
    assert days_not_working(work) == {date(2027, 3, 3), date(2027, 3, 4)}
