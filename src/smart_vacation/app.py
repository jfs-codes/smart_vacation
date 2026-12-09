import httpx
import streamlit as st

from smart_vacation.holidays import get_days_off, get_optional_holidays
from smart_vacation.planner import find_breaks, find_deals, make_plan, vacation_days

st.title("Smart Vacation")
st.write("Get the most days off for your vacation days")

year = st.number_input("Year", min_value=2025, max_value=2035, value=2027)
vacation = st.number_input("Vacation days", min_value=0, max_value=50, value=10)
extra = st.number_input(
    "Extra days off (e.g. senior days)", min_value=0, max_value=20, value=0
)

try:
    optional = get_optional_holidays(year)
except httpx.HTTPError:
    optional = []
also_off = st.multiselect("Which of these do you also get off?", optional)

if st.button("Plan my vacation"):
    budget = vacation + extra
    try:
        days_off = get_days_off(year, set(also_off))
        plan = make_plan(find_deals(year, days_off), budget)
        for b in find_breaks(year, plan, days_off):
            st.write(f"**{b.start} to {b.end}**: use {b.cost}, get {b.length} days off")
        st.write(f"Days left over: {budget - len(vacation_days(plan))}")
    except httpx.HTTPError:
        st.error("Could not reach the holiday service. Try again later")
