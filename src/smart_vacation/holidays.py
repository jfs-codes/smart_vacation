import httpx


def fetch_holidays(year: int) -> list[dict]:
    url = f"https://date.nager.at/api/v3/PublicHolidays/{year}/DK"
    response = httpx.get(url, timeout=10)
    response.raise_for_status()
    return response.json()

if __name__ == "__main__":
    for holiday in fetch_holidays(2027):
        print(holiday["date"], holiday["localName"])