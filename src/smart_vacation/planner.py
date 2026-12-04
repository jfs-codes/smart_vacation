from dataclasses import dataclass
from datetime import date, timedelta

from smart_vacation.workdays import is_work_day

ONE_DAY = timedelta(days=1)

@dataclass
class Deal:
    start: date
    end: date
    cost: int
    days_off: int


def count_days_off(day: date, step: timedelta, days_off: set[date]) -> int: 
    count = 0
    while not is_work_day(day, days_off):
        count += 1
        day += step 
    return count

if __name__ == "__main__":
    days_off = {date(2027, 12, 24)}
    print(count_days_off(date(2027, 12, 23), ONE_DAY, days_off))
    print(count_days_off(date(2027, 12, 24), ONE_DAY, days_off))
    print(count_days_off(date(2027, 12, 25), ONE_DAY, days_off))
    print(count_days_off(date(2027, 12, 26), -ONE_DAY, days_off))
