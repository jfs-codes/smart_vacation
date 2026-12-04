from datetime import date


def is_work_day(day: date, days_off: set[date]) -> bool:
    is_weekday = day.weekday() < 5  # Monday is 0, Friday is 4
    return is_weekday and day not in days_off


if __name__ == "__main__":
    days_off = {date(2027, 12, 24)}
    print(is_work_day(date(2027, 12, 23), days_off))
    print(is_work_day(date(2027, 12, 24), days_off))
    print(is_work_day(date(2027, 12, 25), days_off))
