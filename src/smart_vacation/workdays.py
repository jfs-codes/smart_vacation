from datetime import date, timedelta


def is_work_day(day: date, days_off: set[date]) -> bool:
    return day not in days_off


def weekends(year: int) -> set[date]:
    days = set()
    day = date(year, 1, 1)
    while day.year == year:
        if day.weekday() >= 5:  # Saturday is 5, Sunday is 6
            days.add(day)
        day += timedelta(days=1)
    return days
