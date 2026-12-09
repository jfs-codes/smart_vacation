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


@dataclass
class Break:
    start: date
    end: date
    cost: int
    length: int


def count_days_off(day: date, step: timedelta, days_off: set[date]) -> int:
    count = 0
    while not is_work_day(day, days_off):
        count += 1
        day += step
    return count


def find_deals(year: int, days_off: set[date]) -> list[Deal]:
    deals = []
    day = max(date(year, 1, 1), date.today())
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


def find_breaks(year: int, plan: list[Deal], days_off: set[date]) -> list[Break]:
    vacation = vacation_days(plan)
    all_off = days_off | vacation
    breaks = []
    day = date(year, 1, 1)
    last_day = date(year, 12, 31)
    while day <= last_day:
        if is_work_day(day, all_off):
            day += ONE_DAY
        else:
            start = day
            cost = 0
            while not is_work_day(day, all_off):
                if day in vacation:
                    cost += 1
                day += ONE_DAY
            if cost > 0:
                end = day - ONE_DAY
                breaks.append(Break(start, end, cost, (end - start).days + 1))
    return breaks


if __name__ == "__main__":
    from smart_vacation.holidays import get_days_off

    year = int(input("Year: "))
    budget = int(input("Vacation days: "))
    days_off = get_days_off(year, {"Juleaftensdag", "Nytårsaftensdag"})
    plan = make_plan(find_deals(year, days_off), budget)
    for b in find_breaks(year, plan, days_off):
        print(f"{b.start} to {b.end} use {b.cost}, get {b.length} off")

    print(f"Days left over: {budget - len(vacation_days(plan))}")
