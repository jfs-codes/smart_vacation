from datetime import date

from smart_vacation.planner import Deal, find_deals, make_plan, skip_months


def test_find_deals_finds_work_days_between_days_off():
    # Monday March 1st to Sunday March 7th 2027, weekends off
    days_off = {date(2027, 3, 6), date(2027, 3, 7)}
    deals = find_deals(date(2027, 3, 1), date(2027, 3, 7), days_off)
    assert len(deals) == 1
    assert deals[0].cost == 5


def test_make_plan_picks_best_deal_first():
    good = Deal(date(2027, 5, 6), date(2027, 5, 6), 1, 4)
    bad = Deal(date(2027, 6, 7), date(2027, 6, 11), 5, 9)
    assert make_plan([bad, good], 1, set()) == [good]


def test_make_plan_puts_must_month_first():
    good = Deal(date(2027, 5, 6), date(2027, 5, 6), 1, 4)
    july = Deal(date(2027, 7, 5), date(2027, 7, 5), 1, 2)
    assert make_plan([good, july], 1, {7}) == [july]


def test_skip_months_removes_never_months():
    may = Deal(date(2027, 5, 6), date(2027, 5, 6), 1, 4)
    dec = Deal(date(2027, 12, 6), date(2027, 12, 6), 1, 3)
    assert skip_months([may, dec], {12}) == [may]
