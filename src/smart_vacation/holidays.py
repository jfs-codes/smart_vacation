from datetime import date

import httpx


def fetch_holidays(year: int) -> list[dict]:
    url = f"https://date.nager.at/api/v3/PublicHolidays/{year}/DK"
    response = httpx.get(url, timeout=10)
    response.raise_for_status()
    return response.json()


def get_days_off(year: int, extra_days: set[str]) -> set[date]:
    days_off = set()
    for holiday in fetch_holidays(year):
        if "Public" in holiday["types"] or holiday["localName"] in extra_days:
            days_off.add(date.fromisoformat(holiday["date"]))
    return days_off


def get_optional_holidays(year: int) -> list[str]:
    names = []
    for holiday in fetch_holidays(year):
        if "Public" not in holiday["types"]:
            names.append(holiday["localName"])
    return names


if __name__ == "__main__":
    year = int(input("Year: "))
    try:
        print(sorted(get_days_off(year, {"Juleaftensdag"})))
    except httpx.HTTPError:
        print("Could not reach the holiday service. Try again later")
