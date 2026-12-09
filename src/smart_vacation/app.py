from datetime import date

import httpx
import streamlit as st

from smart_vacation.holidays import get_days_off, get_optional_holidays
from smart_vacation.planner import find_breaks, find_deals, make_plan, vacation_days
from smart_vacation.workdays import weekends

st.title("Smart Vacation")
st.write("Get the most days off for your vacation days")

this_year = date.today().year

year = st.number_input("Year", min_value=this_year, max_value=9998, value=this_year)
vacation = st.number_input("Vacation days", min_value=1, value=25)
extra = st.number_input("Extra days off (e.g. senior days)", min_value=0, value=0)

try:
    optional = get_optional_holidays(year)
except httpx.HTTPError:
    optional = []
also_off = st.multiselect("Which of these do you also get off?", optional)

if st.button("Plan my vacation"):
    budget = vacation + extra
    try:
        days_off = get_days_off(year, set(also_off)) | weekends(year) | weekends(year + 1)
        first_day = max(date(year, 1, 1), date.today())
        last_day = date(year, 12, 31)
        plan = make_plan(find_deals(first_day, last_day, days_off), budget)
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
    except httpx.HTTPError:
        st.error("Could not reach the holiday service. Try again later")
