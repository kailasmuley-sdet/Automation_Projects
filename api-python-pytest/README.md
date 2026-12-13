# Python API Test Automation Framework (Restful Booker)

[![API - Pytest Suite](https://github.com/kailasmuley-sdet/Automation_Projects/actions/workflows/api-tests.yml/badge.svg)](https://github.com/kailasmuley-sdet/Automation_Projects/actions/workflows/api-tests.yml)
[![Live Allure Report](https://img.shields.io/badge/Allure_Report-Live_Dashboard-brightgreen)](https://kailasmuley-sdet.github.io/Automation_Projects/)

Modular REST API test automation framework built with **Python**, **Pytest**, **Requests**, **JSON Schema**, **Docker Compose**, **Allure**, and **GitHub Actions** targeting the [Restful Booker API](https://restful-booker.herokuapp.com/).

## Architecture Highlights

* **Service Object (API Client) Pattern:** Encapsulates HTTP sessions, headers, auth cookies, and endpoints inside `clients/auth_client.py` and `clients/booking_client.py` so test files stay focused on assertions.
* **Self-Cleaning Pytest Fixtures:** Session-scoped auth token reuse and function-scoped booking setup/teardown (`tests/conftest.py`) keep every test isolated and idempotent.
* **Contract Testing with JSON Schema:** Validates response structure, types, required fields, and `YYYY-MM-DD` date formats against standalone schemas in `schemas/`.
* **Automated Multi-Format Reporting:** Every `pytest` run generates a standalone `pytest-html` report, CI-friendly `junit.xml`, and an automatically compiled single-file **Allure HTML dashboard** via a `pytest_unconfigure` hook.
* **Containerized & CI-Ready:** Runs identically via `Dockerfile`, `docker-compose.yml` (with environment-driven config and mounted report volumes), and path-filtered GitHub Actions CI.

## Tech Stack

| Layer | Tools & Practices |
| :--- | :--- |
| **Language & Runner** | Python 3.14, Pytest, `pytest.mark.parametrize` |
| **HTTP & Config** | `requests.Session()`, `python-dotenv`, `.env.example` |
| **Contract Validation** | `jsonschema` (`schemas/*.json` + custom assertion helper) |
| **Reporting** | `pytest-html`, JUnit XML, `allure-pytest` + automated Allure 3 single-file HTML & GitHub Pages |
| **Containerization & CI/CD** | Docker (`python:3.14-slim`), Docker Compose, GitHub Actions (`ubuntu-latest`) |

## Project Structure

```text
api-python-pytest/
├── clients/
│   ├── auth_client.py             # /auth token client
│   └── booking_client.py          # /booking CRUD & raw-payload client
├── schemas/
│   ├── auth_token_schema.json     # Contract for POST /auth
│   ├── booking_schema.json        # Contract for GET/PUT/PATCH /booking/{id}
│   └── create_booking_schema.json # Contract for POST /booking
├── tests/
│   ├── conftest.py                # Shared fixtures, HTML title & auto-Allure hook
│   ├── test_health.py             # Ping endpoint health check (1 test)
│   ├── test_auth.py               # Valid login & parameterized invalid logins (6 tests)
│   ├── test_booking_crud.py       # Create, Read, Filter, PUT, PATCH, Delete (6 tests)
│   └── test_booking_negative.py   # 400, 403, 404, 405, 500 & optional-field checks (13 tests)
├── utils/
│   ├── config.py                  # Environment variable loader
│   ├── payloads.py                # Dynamic booking payload factory
│   └── schema_validator.py        # JSON schema validation helper
├── .dockerignore
├── .env.example
├── Dockerfile
├── docker-compose.yml
├── pytest.ini
└── requirements.txt
```

## Test Coverage (26 Automated Checks)

* **Health Check (1):** Verifies API availability (`GET /ping` returns `201`).
* **Authentication (6):** Validates token issuance + schema contract and 5 parameterized invalid/missing credential payloads.
* **Booking CRUD Lifecycle (6):** Covers `POST /booking`, `GET /booking/{id}`, query filtering (`firstname`/`lastname`), full replacement (`PUT`), partial update (`PATCH`), and deletion (`DELETE` + `404` verification) with JSON schema checks.
* **Negative & Edge Cases (13):** Covers `404` unknown/non-numeric IDs, `403` unauthorized `PUT`/`PATCH`/`DELETE`, `405` delete on missing ID, `500` missing required fields, `400` malformed JSON, and omitting optional `additionalneeds`.

## How to Run

### 1. Local Execution (Virtual Environment)
```bash
cd api-python-pytest
python -m venv .venv

# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
pytest
```

Reports generated automatically in `reports/`:
* `reports/report.html` (Pytest HTML)
* `reports/junit.xml` (JUnit XML)
* `reports/allure-report/index.html` (Consolidated Allure HTML — requires Node.js/`npx` in `PATH`)

*(To skip local Allure HTML compilation during quick runs, set `AUTO_ALLURE_REPORT=false`.)*

### 2. Docker & Docker Compose Execution
```bash
cd api-python-pytest

# Build and run via Docker Compose (mounts ./reports automatically)
docker compose run --build --rm api-tests

# Override environment variables at runtime
BASE_URL=[https://restful-booker.herokuapp.com](https://restful-booker.herokuapp.com) docker compose run --rm api-tests

# Or run standalone Docker image
docker build -t api-python-pytest .
docker run --rm api-python-pytest
```

## CI/CD Pipeline

Every push or pull request touching `api-python-pytest/` triggers `.github/workflows/api-tests.yml`:
1. Installs pinned Python 3.14 dependencies with pip caching.
2. Executes all 26 tests and auto-generates Pytest HTML, JUnit XML, and consolidated Allure HTML reports.
3. Uploads all reports as the `api-test-reports` artifact (14-day retention).
4. Publishes the Allure HTML dashboard to **GitHub Pages** (`gh-pages`).
5. Verifies the `Dockerfile` builds cleanly.