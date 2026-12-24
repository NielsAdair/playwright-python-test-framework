# Playwright + Python Test Automation Portfolio

![Playwright tests](https://github.com/NielsAdair/playwright-python-test-framework/actions/workflows/tests.yml/badge.svg)

An end-to-end test suite built with **Playwright**, **pytest** and the **Page Object Model**, covering both UI and API testing, with tests running automatically in **GitHub Actions** on every push.

- **UI tests** run against [SauceDemo](https://www.saucedemo.com), a practice e-commerce site.
- **API tests** run against [Restful-Booker](https://restful-booker.herokuapp.com), a practice REST API.
- **Healthcare API tests** run against the public [HAPI FHIR R4](https://hapi.fhir.org) test server, using made-up patients only.

All three are public systems intended for testing and practice.

## What it covers

| Area | Tests |
| --- | --- |
| Login | Valid login; wrong password, locked-out user, empty fields (data-driven); protected page blocked without login |
| Products | Product count; sorting by price and name (data-driven); cart badge on add and remove; product images |
| Checkout | Full purchase, with the subtotal checked against item prices; required-field validation (data-driven) |
| API | Create, read, update and delete a booking; update with a bad token (403); deleted and missing bookings (404); invalid payload |
| FHIR API | Server supports FHIR R4; create, read, search, update and delete a patient; version number increases on update; deleted patient (410) and unknown patient (404); invalid gender code rejected |

### Known defects the suite documents

Tests marked `xfail` document real defects in the systems under test:

- **SauceDemo `problem_user`** sees the same image for every product.
- **Restful-Booker** returns `500 Internal Server Error` for a booking with missing fields, where `400 Bad Request` is expected.

## How to run it

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m playwright install chromium

pytest                 # everything
pytest -m smoke        # quick smoke tests only
pytest -m api          # Restful-Booker API tests only
pytest -m fhir         # FHIR healthcare API tests only
pytest --headed        # watch the browser
```

An HTML report is written to `reports/report.html`. When a test fails, a screenshot and a Playwright trace are saved in `test-results/`. Open a trace with:

```bash
playwright show-trace test-results/<test-folder>/trace.zip
```

## Project structure

```
pages/            Page objects: one class per screen, holding its locators and actions
tests/ui/         Browser tests
tests/api/        API tests and their fixtures
tests/fhir/       FHIR healthcare API tests and their fixtures
bruno/            The same API checks as a Bruno collection
conftest.py       Shared fixtures (login, logged-in start)
data.py           Test data
pytest.ini        Base URL, browser, reports, markers
.github/workflows CI pipeline
```

## Test strategy

- **Risk first.** Login and checkout are the money paths, so they get smoke tests and negative cases.
- **Check results, not just clicks.** The checkout test confirms the subtotal adds up; the API update test reads the booking back to confirm the change was saved.
- **Negative and boundary cases** are data-driven with `pytest.mark.parametrize`, so adding a case is one line.
- **Independent tests.** Each test creates its own data and cleans up, so tests can run in any order.
- **Stable locators.** Elements are found by `data-test` attributes, not by layout or styling.
- **Out of scope:** visual regression, performance, and cross-browser runs. These would be next steps for a real product.
# Playwright + Python Test Automation Portfolio

An end-to-end test suite built with **Playwright**, **pytest** and the **Page Object Model**, covering both UI and API testing, with tests running automatically in **GitHub Actions** on every push.

- **UI tests** run against [SauceDemo](https://www.saucedemo.com), a practice e-commerce site.
- **API tests** run against [Restful-Booker](https://restful-booker.herokuapp.com), a practice REST API.

Both sites are built for test-automation practice.

## What it covers

| Area | Tests |
| --- | --- |
| Login | Valid login; wrong password, locked-out user, empty fields (data-driven); protected page blocked without login |
| Products | Product count; sorting by price and name (data-driven); cart badge on add and remove; product images |
| Checkout | Full purchase, with the subtotal checked against item prices; required-field validation (data-driven) |
| API | Create, read, update and delete a booking; update with a bad token (403); deleted and missing bookings (404); invalid payload |

### Known defects the suite documents

Tests marked `xfail` document real defects in the systems under test:

- **SauceDemo `problem_user`** sees the same image for every product.
- **Restful-Booker** returns `500 Internal Server Error` for a booking with missing fields, where `400 Bad Request` is expected.

## How to run it

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m playwright install chromium

pytest                 # everything
pytest -m smoke        # quick smoke tests only
pytest -m api          # API tests only
pytest --headed        # watch the browser
```

An HTML report is written to `reports/report.html`. When a test fails, a screenshot and a Playwright trace are saved in `test-results/`. Open a trace with:

```bash
playwright show-trace test-results/<test-folder>/trace.zip
```

## Project structure

```
pages/            Page objects: one class per screen, holding its locators and actions
tests/ui/         Browser tests
tests/api/        API tests and their fixtures
conftest.py       Shared fixtures (login, logged-in start)
data.py           Test data
pytest.ini        Base URL, browser, reports, markers
.github/workflows CI pipeline
```

## Test strategy

- **Risk first.** Login and checkout are the money paths, so they get smoke tests and negative cases.
- **Check results, not just clicks.** The checkout test confirms the subtotal adds up; the API update test reads the booking back to confirm the change was saved.
- **Negative and boundary cases** are data-driven with `pytest.mark.parametrize`, so adding a case is one line.
- **Independent tests.** Each test creates its own data and cleans up, so tests can run in any order.
- **Stable locators.** Elements are found by `data-test` attributes, not by layout or styling.
- **Out of scope:** visual regression, performance, and cross-browser runs. These would be next steps for a real product.
- 
![Playwright tests](https://github.com/NielsAdair/playwright-python-test-framework/actions/workflows/tests.yml/badge.svg)
