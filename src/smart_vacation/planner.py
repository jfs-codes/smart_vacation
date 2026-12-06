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

def score(deal: Deal) -> float:
    return deal.days_off / deal.cost

def make_plan(deals: list[Deal], budget: int) -> list[Deal]:
    plan = []
    for deal in sorted(deals, key=score, reverse=True):
        if deal.cost <= budget:
            plan.append(deal)
            budget -= deal.cost
    return plan

def vacation_days(plan: list[Deal]) -> set[date]:
    days = set()
    for deal in plan:
        day = deal.start
        while day <= deal.end:
            days.add(day)
            day += ONE_DAY
    return days

if __name__ == "__main__":
    test_plan = [Deal(date(2027, 3, 22), date(2027, 3, 24), 3, 10)]
    print(sorted(vacation_days(test_plan)))
    
    from smart_vacation.holidays import get_days_off

    year = int(input("Year: "))
    budget = int(input("Vacation days: "))
    days_off = get_days_off(year, {"Juleaftensdag", "Nytårsaftensdag"})
    for deal in make_plan(find_deals(year, days_off), budget):
        print(f"{deal.start} to {deal.end}: use {deal.cost}, get {deal.days_off} off")