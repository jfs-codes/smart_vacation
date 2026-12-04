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

def find_deals(year: int, days_off: set[date]) -> list[Deal]:
    deals = []
    day = date(year, 1, 1)
    last_day = date(year, 12, 31)
    while day <= last_day:
        if is_work_day(day, days_off):
            start = day
            while day <= last_day and is_work_day(day, days_off):
                day += ONE_DAY
            end = day - ONE_DAY
            cost = (end - start).days + 1
            before = count_days_off(start - ONE_DAY, -ONE_DAY, days_off)
            after = count_days_off(end + ONE_DAY, ONE_DAY, days_off)
            deals.append(Deal(start, end, cost, before + cost + after))
        else:
            day += ONE_DAY
    return deals

if __name__ == "__main__":
    days_off = {date(2027, 3, 25), date(2027, 3, 26), date(2027, 3, 29)}
    for deal in find_deals(2027, days_off):
        if deal.start.month == 3:
            print(deal)
