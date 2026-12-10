# Smart Vacation

A Streamlit app that plans your vacation days around Danish public holidays, so you get the most days off in a row.

**Try it live:** (https://smart-vacation.streamlit.app/)

## How it works
Choose how you work:
- **Monday to Friday:** the app fetches Danish holidays for the chosen year from the Nager.Date API. You can tick extra days you also get off (like Christmas Eve).
- **Shift schedule:** for nurses, flight attendants and others with scattered shifts. Pick your work days or stretches in a calendar. Every day between them counts as a day off.

Then the app finds every stretch of work days between days off, and picks the stretches that give the most days off per vacation day, until your vacation days run out.

## Run it
You need [uv](https://docs.astral.sh/uv/) installed.

```
git clone https://github.com/jfs-codes/smart_vacation.git
cd smart_vacation
uv sync
uv run streamlit run src/smart_vacation/app.py
```

Or with Docker:
```
docker build -t smart-vacation .
docker run -p 8501:8501 smart-vacation
```

The app opens in your browser at http://localhost:8501. 

## Tests
```
uv run pytest
```