# interview_task

Starter package for test automation interviews: pytest + Playwright tests against public targets.

- UI: [Sauce Demo](https://www.saucedemo.com)
- API: [Restful-Booker](https://restful-booker.herokuapp.com/apidoc/index.html)
- SQL: in-memory SQLite shop database seeded from `tests/sql/seed.sql`
- OOP: implement `src/interview_task/shop.py` (the spec is in its docstrings)

## Setup

Requires Python 3.12+ (tested on 3.12, 3.13 and 3.14).

```bash
python3.12 -m venv .venv && source .venv/bin/activate   # any Python 3.12+ works
pip install -e ".[dev]"
playwright install chromium
```

## Run

```bash
pytest              # all tests
pytest -m ui        # frontend only
pytest -m api       # API only
pytest -m sql       # SQL only
pytest -m oop       # OOP task (add -k Basic / Intermediate / Advanced for one level)
pytest --headed     # watch the browser
sqlite3 -init tests/sql/seed.sql   # poke the SQL data interactively
ruff check . && ruff format --check .
```
