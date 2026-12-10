from datetime import date

import httpx
import streamlit as st

from smart_vacation.holidays import get_days_off, get_optional_holidays
from smart_vacation.planner import (
    find_breaks,
    find_deals,
    make_plan,
    skip_months,
    vacation_days,
)
from smart_vacation.workdays import days_in_stretch, days_not_working, weekends

MONTHS = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
]


def month_numbers(names: list[str]) -> set[int]:
    numbers = set()
    for name in names:
        numbers.add(MONTHS.index(name) + 1)
    return numbers


def show_plan(
    first_day: date,
    last_day: date,
    days_off: set[date],
    budget: int,
    never: set[int],
    must: set[int],
):
    deals = skip_months(find_deals(first_day, last_day, days_off), never)
    plan = make_plan(deals, budget, must)
    rows = []
    total_off = 0
    for b in find_breaks(first_day, last_day, plan, days_off):
        rows.append(
            {
                "From": f"{b.start:%d.%m.%Y}",
                "To": f"{b.end:%d.%m.%Y}",
                "Vacation days": str(b.cost),
                "Days off": str(b.length),
            }
        )
        total_off += b.length
    used = len(vacation_days(plan))
    rows.append(
        {
            "From": "**Total**",
            "To": "",
            "Vacation days": f"**{used}/{budget}**",
            "Days off": f"**{total_off}**",
        }
    )
    st.table(rows, hide_index=True)
    for month in must:
        found = False
        for deal in plan:
            if deal.start.month == month:
                found = True
        if not found:
            st.warning(f"Could not fit any vacation in {MONTHS[month - 1]}")


st.title("Smart Vacation")
st.write("Get the most days off for your vacation days")

work_type = st.radio("How do you work?", ["Monday to Friday", "Shift schedule"])
vacation = st.number_input("Vacation days", min_value=1, value=25)
extra = st.number_input("Extra days off (e.g. senior days)", min_value=0, value=0)
budget = vacation + extra
never = month_numbers(st.multiselect("Months you never want vacation in", MONTHS))
must = month_numbers(st.multiselect("Months you must have vacation in", MONTHS))

if work_type == "Monday to Friday":
    this_year = date.today().year
    year = st.number_input("Year", min_value=this_year, max_value=9998, value=this_year)

    try:
        optional = get_optional_holidays(year)
    except httpx.HTTPError:
        optional = []
    also_off = st.multiselect("Which of these do you also get off?", optional)

    if st.button("Plan my vacation"):
        try:
            days_off = (
                get_days_off(year, set(also_off)) | weekends(year) | weekends(year + 1)
            )
            first_day = max(date(year, 1, 1), date.today())
            last_day = date(year, 12, 31)
            show_plan(first_day, last_day, days_off, budget, never, must)
        except httpx.HTTPError:
            st.error("Could not reach the holiday service. Try again later")
else:
    if "stretches" not in st.session_state:
        st.session_state.stretches = []

    picked = st.date_input(
        "When do you work? Click one day, or a first and last day",
        value=(),
        min_value=date.today(),
        format="DD.MM.YYYY",
    )
    if st.button("Add") and picked:
        stretch = (picked[0], picked[-1])
        if stretch not in st.session_state.stretches:
            st.session_state.stretches.append(stretch)
    if st.button("Clear all"):
        st.session_state.stretches = []

    work_dates = set()
    for first, last in st.session_state.stretches:
        work_dates |= days_in_stretch(first, last)
        col1, col2 = st.columns([4, 1])
        if first == last:
            col1.write(f"{first:%d.%m.%Y}")
        else:
            col1.write(f"{first:%d.%m.%Y} to {last:%d.%m.%Y}")
        if col2.button("Remove", key=f"remove {first} {last}"):
            st.session_state.stretches.remove((first, last))
            st.rerun()

    if st.button("Plan my vacation"):
        if work_dates:
            days_off = days_not_working(work_dates)
            show_plan(min(work_dates), max(work_dates), days_off, budget, never, must)
        else:
            st.warning("Add your work days first")
