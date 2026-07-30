# Claroty Bitcoin Automation app and Testing suite #

## Author ##

- Name: `Alfredo Kofman`
- LinkedIn: `https://www.linkedin.com/in/alfredokofman/`
- GitHub: `https://github.com/AlfredoCSharp/claroty-bitcoin-automation`
-----------------------------------------------------------------------------------------------------------------------------------------------------------------
-----------------------------------------------------------------------------------------------------------------------------------------------------------------
## Overview ##
A production-quality QA Automation project demonstrating modern software testing principles including API automation, layered architecture, domain-driven design, automated reporting, CI/CD readiness, and comprehensive testing.

This project collects Bitcoin spot-price data from Coinbase, converts each sample into a validated domain object, stores per-run JSON output, generates a graph, and emails a report.
-----------------------------------------------------------------------------------------------------------------------------------------------------------------
-----------------------------------------------------------------------------------------------------------------------------------------------------------------
## Highlights ##

✔ REST API Automation

✔ Clean Architecture

✔ Domain Model

✔ 100+ Tests

✔ Unit / Integration / E2E

✔ Email Reporting

✔ Graph Generation

✔ Logging

✔ Error Handling

-----------------------------------------------------------------------------------------------------------------------------------------------------------------
-----------------------------------------------------------------------------------------------------------------------------------------------------------------
## Design Decisions ##

• Domain model instead of dictionaries

• Separation of API and business logic

• Dependency injection where possible

• Unit tests isolated from external services

• Live tests separated with pytest markers

• Configuration outside business logic

• Structured logging
-----------------------------------------------------------------------------------------------------------------------------------------------------------------
-----------------------------------------------------------------------------------------------------------------------------------------------------------------

## Quick Start ##
 
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m pytest -m "not live and not stress and not manual"

# Run tests (recommended)
python -m pytest -m "not live and not stress and not manual" --disable-results-email

# Run the application
python main.py --duration 1 --interval 5



The codebase follows a layered structure and a practical QA-focused test strategy:

```text
api/
bl/
models/
utils/
tests/
main.py
```

## Project Structure

```text
claroty-bitcoin-automation/
|-- api/
|   `-- bitcoin_client.py
|-- bl/
|   `-- bitcoin_service.py
|-- models/
|   `-- btc_price_record.py
|-- scripts/
|   `-- run_tests.py
|-- tests/
|   |-- e2e/
|   |   `-- test_main_workflow.py
|   |-- integration/
|   |   |-- test_file_handler_graph_integration.py
|   |-- live/
|   |   |-- test_api_client_live.py
|   |   |-- test_api_connectivity.py
|   |   |-- test_bitcoin_service_live.py
|   |   |-- test_live_smoke.py
|   |   |-- test_local_pipeline_live.py
|   |   |-- test_manual_e2e.py
|   |   |-- test_real_email.py
|   |   `-- test_service_file_handler_live.py
|   |-- stress/
|   |   `-- test_local_pipeline_stress.py
|   |-- unit/
|   |   |-- test_api_client.py
|   |   |-- test_bitcoin_service.py
|   |   |-- test_btc_price_record.py
|   |   |-- test_collection_logic.py
|   |   |-- test_email_sender.py
|   |   |-- test_file_handler.py
|   |   `-- test_graph_generator.py
|   `-- conftest.py
|-- utils/
|   |-- email_sender.py
|   |-- file_handler.py
|   |-- graph_generator.py
|   |-- logger.py
|   |-- run_artifacts.py
|   `-- run_summary.py
|-- main.py
|-- pytest.ini
|-- requirements.txt
`-- README.md
```

Generated at runtime but not part of the clean source tree:

- `logs/`
- `report.html`
- `report_artifacts/`
- `test_runs/`
- caches such as `__pycache__/`, `.pytest_cache/`, and virtual-environment folders

## Architecture

- `api/bitcoin_client.py`: Fetches raw JSON from Coinbase only.
- `models/btc_price_record.py`: Defines `BTCPriceRecord`, the validated domain model.
- `bl/bitcoin_service.py`: Converts raw API JSON into domain objects and coordinates persistence.
- `utils/file_handler.py`: Saves and loads `BTCPriceRecord` objects from JSON files.
- `utils/graph_generator.py`: Reads stored records and generates the PNG graph.
- `utils/email_sender.py`: Sends the final report email with the graph attached.
- `main.py`: Orchestrates the full workflow from the command line.

## Graph Design Considerations

The graph uses normalized sampling intervals to ensure consistent spacing on the time axis.

Instead of plotting based on actual request completion time (which can vary due to network latency or retries), the system:

- uses scheduled sampling timestamps for the x-axis
- preserves actual collection timestamps for diagnostics
- avoids visual distortion caused by delayed or failed requests

This approach ensures the graph remains visually consistent while preserving accurate runtime behavior.


## Prerequisites

- Python 3.11+ recommended
- Internet access for the Coinbase API
- SMTP credentials if you want to send the email report

## Email Setup

The application still supports real email delivery during a normal run through `main.py`.
Customers only need to provide their own SMTP details in a local `.env` file.

1. Copy `.env.example` to `.env`.
2. Replace the placeholder values with the sender and recipient details you want to use.
3. For Gmail, create an App Password in the Google account and use that value for `EMAIL_PASSWORD`.
4. Set `EMAIL_RECEIVER` to the inbox that should receive the generated report.

Example `.env`:

```env
EMAIL_SENDER=your_email@example.com
EMAIL_PASSWORD=your_gmail_app_password
EMAIL_RECEIVER=recipient@example.com
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
```

Notes:

- To send the report to the same Gmail inbox that sends it, set `EMAIL_SENDER` and `EMAIL_RECEIVER` to the same address.
- Any SMTP provider that supports authenticated `STARTTLS` can be used by changing `SMTP_SERVER` and `SMTP_PORT`.
- `python -m pytest` runs the automated tests and can send a post-run results email when SMTP settings are configured.
- `python main.py --duration 1 --interval 5` runs the real workflow and sends the report email when the SMTP settings are valid.
- `python main.py --duration 1 --duration-unit hours --interval 1 --interval-unit minutes` runs the exact one-hour live workflow described in the assignment.
- Keep `.env` private. It is already ignored by git.

`python -m pytest` can also send a post-run results email when SMTP settings are configured, unless you explicitly disable it with:

```powershell
python -m pytest --disable-results-email
```

You can also disable the post-run test-results email with an environment variable:

```powershell
$env:DISABLE_TEST_RESULTS_EMAIL="1"
python -m pytest
```

## Installation

### Windows

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install --upgrade pip
pip install -r requirements.txt
```

### Mobile Devices

Mobile execution is best for tests and light experimentation. Long-running collection, graph rendering, and email delivery depend on the capabilities of the app you use.

- Android with Termux:

```bash
pkg update
pkg install python
python -m pip install --upgrade pip
pip install -r requirements.txt
```

- Android with Pydroid 3:
  Install Python packages from the Pydroid terminal using `pip install -r requirements.txt`.

- iPhone/iPad:
  Use a terminal-capable Python app such as Pythonista or a remote development environment. Native iOS Python environments may have limitations around background execution, plotting backends, or SMTP access.

## Run the Application

Run one collection session from the terminal:

### Windows

```powershell
python main.py --duration 1 --interval 5
python main.py --duration 1 --duration-unit hours --interval 1 --interval-unit minutes
python main.py --duration 90 --duration-unit seconds --interval 30 --interval-unit seconds
python main.py --duration 2 --duration-unit days --interval 15 --interval-unit minutes
```

### macOS

```bash
python3 main.py --duration 1 --interval 5
```

### Mobile

```bash
python main.py --duration 1 --interval 5
```

What happens during a run:

- The API layer requests the latest BTC/USD spot price from `https://api.coinbase.com/v2/prices/BTC-USD/spot`.
- The service layer converts the payload into a `BTCPriceRecord`.
- Generated artifacts are stored under a timestamped run folder such as `test_runs/2026-04-22_09-36-46/`.
- The run JSON is saved there as `btc_prices_2026-04-22_09-36-46.json`.
- A graph image is generated there as `btc_graph.png`.
- A graph metadata file is generated there as `btc_graph.meta.json`.
- A run summary manifest is generated there as `btc_prices_..._run_summary.json`.
- A rich HTML report email is sent if SMTP settings are configured correctly.
- The email highlights the maximum Bitcoin price and shows the generated graph at the top of the message.
- Logs are written to `logs/app.log`.

If the email is not delivered:

- Verify that `EMAIL_PASSWORD` is a Gmail App Password rather than the normal Gmail sign-in password.
- Confirm that `EMAIL_SENDER` and `EMAIL_RECEIVER` are set to valid addresses.
- Check `logs/app.log` and the generated `*_run_summary.json` file for the exact SMTP error.

## Output Files

- `test_runs/YYYY-MM-DD_HH-MM-SS/btc_prices_YYYY-MM-DD_HH-MM-SS.json`: Raw persisted samples for a single run
- `test_runs/YYYY-MM-DD_HH-MM-SS/btc_graph.png`: Graph generated from the current run output
- `test_runs/YYYY-MM-DD_HH-MM-SS/btc_graph.meta.json`: Metadata describing min/max/latest values and sample count
- `test_runs/YYYY-MM-DD_HH-MM-SS/btc_prices_..._run_summary.json`: Structured success/failure summary for the run
- `logs/app.log`: Runtime logs for application runs
- `logs/pytest.log`: Default pytest log file for direct `python -m pytest` runs
- `report.html`: Default pytest HTML report path for direct `python -m pytest` runs

Each JSON entry looks like this:

```json
{
  "scheduled_at": "2026-04-22T09:36:46+03:00",
  "collected_at": "2026-04-22T09:36:47+03:00",
  "price_usd": 50000.12
}
```

## Test Strategy

The project uses a test pyramid:

- `tests/unit`: deterministic tests for individual modules using mocks, stubs, local files, or fixed data
- `tests/integration`: deterministic local component collaboration using real files and real internal interactions
- `tests/e2e`: workflow execution through `main(argv=...)` with external boundaries controlled unless marked live
- `tests/live`: opt-in real external dependency checks, including live Coinbase API, real smoke coverage, and real SMTP/manual scenarios
- `tests/stress`: opt-in repeated local workload tests for collection, persistence, and graph generation

Mock-data tests are kept for debugging and failure-path simulation. Live tests are clearly marked with `live`/`live_api` and can be excluded from daily deterministic runs.

This gives fast feedback at the bottom, stronger component confidence in the middle, and realistic workflow coverage at the top.

The assignment-oriented root test files are:

- `tests/test_api_unit.py`
- `tests/test_service_unit.py`
- `tests/test_file_handler_unit.py`
- `tests/test_graph_unit.py`
- `tests/test_regression.py`

## Test Run Artifacts

For assignment-style test execution, use the helper runner:

```powershell
python scripts/run_tests.py
```

Each invocation creates a complete timestamped run folder:

```text
test_runs/YYYY-MM-DD_HH-MM-SS/
```

That folder contains the reproducible output for the run, including:

- `report.html`
- `coverage/` when coverage is enabled
- `logs/test.log`
- `generated/` with JSON files, graph PNG files, and test-created artifacts
- `report_artifacts/` with linked JSON and log artifacts used by the HTML report
- per-test issue bundles with `bug_report.md`, `bug_report.json`, `copy_paste_summary.txt`, request/response JSON, and logs

## Run Tests

### Raw pytest CLI options

These project-specific options are registered in `tests/conftest.py` and can be passed directly to `python -m pytest`:

| Option | Purpose |
| --- | --- |
| `--disable-results-email` | Prevents the post-run pytest results email, even when SMTP settings are configured. |
| `--run-stress` | Allows tests marked `stress` to run. Stress tests are skipped without this flag. |
| `--run-manual` | Allows tests marked `manual` to run without selecting a manual path directly. |
| `--include-mock-data` | Legacy compatibility flag. Mock-data tests run by marker selection now. |
| `--test-iterations N` | Iteration count for configurable stress-style tests. Default: `5`. |
| `--test-duration-seconds N` | Optional duration budget for configurable loop tests. Default: `0`. |
| `--test-sleep-interval N` | Optional sleep interval for configurable tests. Default: `0`. |
| `--live-workflow-duration-seconds N` | Duration for the configurable live assignment workflow test. Default: `5` for direct pytest. |
| `--live-workflow-interval-seconds N` | Collection interval for the configurable live assignment workflow test. Default: `1` for direct pytest. |

The standard pytest options also work, including `-m`, `-k`, `--collect-only`, `--html`, `--self-contained-html`, `--cov`, and `--cov-report`.

### Markers

Markers are registered in `pytest.ini`:

- `unit`: deterministic focused tests
- `integration`: deterministic local component collaboration
- `e2e`: workflow tests through `main(argv=...)`
- `live`: real external services or production-like side effects
- `email`: email composition, invocation, or real SMTP delivery
- `smoke`: lightweight high-signal validation
- `manual`: explicit opt-in production-like workflows
- `stress`: repeated or longer-running tests
- `assignment_live`: configurable long-running live assignment workflow
- `live_api`: real Coinbase API calls
- `mock_data`: mocked API responses or simulated external failures

### Recommended deterministic run

Use this for normal development when you do not want live API calls, real email, manual tests, or stress tests:

```bash
python -m pytest -m "not live and not stress and not manual" --disable-results-email
```

### Full default pytest run

```bash
python -m pytest
```

This runs the collected suite, including non-manual live tests. Tests marked `stress` and `manual` are skipped by policy unless explicitly enabled. Live tests skip cleanly if Coinbase or SMTP requirements are unavailable.

When SMTP settings are configured, pytest can send a post-run results email to `EMAIL_RECEIVER`. Add `--disable-results-email` to prevent that.

For deterministic local development and for final submission verification, prefer:

```bash
python -m pytest -m "not live and not stress and not manual" --disable-results-email
```

### Run only unit tests

```bash
python -m pytest -m "unit and not live" --disable-results-email
```

### Run only local integration tests

```bash
python -m pytest -m "integration and not live" --disable-results-email
```

### Run only e2e tests without live/manual scenarios

```bash
python -m pytest -m "e2e and not live and not manual" --disable-results-email
```

### Run live API tests

```bash
python -m pytest -m "live and live_api" --disable-results-email
```

### Run smoke coverage

```bash
python -m pytest -m smoke --disable-results-email
```

### Run real email/manual coverage

Manual tests are skipped unless selected with the `manual` marker, a manual test path, or `--run-manual`.

```bash
python -m pytest -m "manual" --run-manual -s --disable-results-email
```

Real SMTP delivery requires `EMAIL_SENDER`, `EMAIL_PASSWORD`, `EMAIL_RECEIVER`, `SMTP_SERVER`, and `SMTP_PORT`.

### Run stress tests

```bash
python -m pytest -m stress --run-stress --test-iterations 25 --test-duration-seconds 2 --test-sleep-interval 0.01 --disable-results-email
```

### Run mock-data tests

```bash
python -m pytest -m mock_data --disable-results-email
```

These tests simulate API failures, invalid JSON, retry conditions, and other edge cases that cannot be reproduced reliably with the live API.

### Run the configurable live assignment workflow test

This is a configurable live API scenario that:

- calls `https://api.coinbase.com/v2/prices/BTC-USD/spot`
- extracts the current Bitcoin price in USD
- saves each sample to JSON at the selected interval
- generates the BPI graph after the run finishes
- validates that the rich HTML email report includes the max Bitcoin price and generated graph

Run the exact one-hour workflow directly with pytest:

```powershell
python -m pytest tests/e2e/test_main_workflow.py::test_live_assignment_workflow --live-workflow-duration-seconds 3600 --live-workflow-interval-seconds 60 --disable-results-email
```

Run a shorter live verification for 90 seconds:

```powershell
python -m pytest tests/e2e/test_main_workflow.py::test_live_assignment_workflow --live-workflow-duration-seconds 90 --live-workflow-interval-seconds 30 --disable-results-email
```

You can set the duration to any number of seconds, from short smoke checks to multi-day runs.

### Run a specific test file or function

```powershell
python -m pytest tests/unit/test_graph_generator.py --disable-results-email
python -m pytest tests/unit/test_graph_generator.py::test_graph_normalized_slots --disable-results-email
```

### Run tests by keyword

```powershell
python -m pytest -k graph --disable-results-email
```

### Run with coverage

Coverage requires `pytest-cov`.

```powershell
python -m pytest -m "not live and not stress and not manual" --disable-results-email --cov=. --cov-report=term-missing
```

### Helper runner commands

The helper runner wraps pytest and creates a timestamped `test_runs/YYYY-MM-DD_HH-MM-SS/` artifact folder.

These flags belong to `python scripts/run_tests.py`, not directly to pytest:

- `--layer all|unit|integration|e2e|stress`
- `--file PATH`
- `--function TEST_NAME`
- `--keyword EXPR`
- `--live-assignment-test`
- `--coverage`
- `--use-mock-data`
- `--mock-data-only`
- `--no-html`
- `--no-artifacts`
- `--test-iterations N`
- `--test-duration-seconds N`
- `--test-sleep-interval N`
- `--live-workflow-duration-seconds N`
- `--live-workflow-interval-seconds N`

Common helper-runner examples:

```powershell
python scripts/run_tests.py
python scripts/run_tests.py --layer unit
python scripts/run_tests.py --layer integration
python scripts/run_tests.py --layer e2e
python scripts/run_tests.py --layer stress
python scripts/run_tests.py --mock-data-only
python scripts/run_tests.py --file tests/unit/test_api_client.py
python scripts/run_tests.py --keyword graph
python scripts/run_tests.py --coverage
python scripts/run_tests.py --layer stress --test-iterations 25 --test-duration-seconds 2 --test-sleep-interval 0.01
python scripts/run_tests.py --live-assignment-test --live-workflow-duration-seconds 3600 --live-workflow-interval-seconds 60
```

The configurable settings can also be provided through environment variables:

```powershell
$env:TEST_ITERATIONS="25"
$env:TEST_DURATION_SECONDS="2"
$env:TEST_SLEEP_INTERVAL="0.01"
$env:LIVE_WORKFLOW_DURATION_SECONDS="90"
$env:LIVE_WORKFLOW_INTERVAL_SECONDS="30"
python -m pytest --run-stress -m stress
```

The suite covers:

- live Coinbase API happy paths for API-facing tests
- mock-data retry, invalid JSON, and unexpected payload simulations as part of the normal suite
- rate limiting, server-error retry handling, and non-retryable API failures
- Domain model validation and serialization
- Service logic and interaction with persistence
- File persistence and corrupted JSON scenarios
- Graph generation edge cases, metadata generation, and record normalization
- Email delivery with mocked SMTP
- Rich HTML report email layout with inline graph display
- Email configuration, login failure, and send failure scenarios
- Collection loop behavior
- Real local integration between service, file handling, and graph creation
- End-to-end workflow success and failure paths, including run summary generation
- Configurable live assignment workflow coverage for long-running real Coinbase collection
- Opt-in stress validation for repeated collection, file writes, and graph generation

Note:

- Not every unit test needs the live API. Purely local units such as the domain model, file handling, graph generation, and email composition still test local behavior directly.
- The live-API tests preflight against Coinbase and skip cleanly if the network is unavailable.
- Real SMTP delivery is only used by explicit live/manual email tests. Deterministic tests verify email composition and sender invocation with mocked SMTP.
- Real email delivery is available in the application run path through `python main.py ...`, using the values from `.env`.
- Real pytest run-summary email delivery is available in the direct `python -m pytest` path, using the same `.env` SMTP settings, unless you disable it.

## HTML Test Report

Running direct `python -m pytest` automatically generates `report.html` because `pytest.ini` enables:

```text
--html=report.html --self-contained-html
```

The report includes:

- Pass/fail status per test
- Environment metadata
- Embedded request JSON for API-oriented tests
- Embedded response JSON for API/service tests
- Links to saved API response JSON artifacts with request date/time in the link name
- Downloadable `Bug Report` and `Bug Report JSON` artifacts per test
- Downloadable `Copy Summary` text files for issue creation and copy/paste
- Actions, expected result, actual result, and application logs for every expanded test

Each bug-report artifact includes:

- test name and test type
- expected result
- actual result
- request and response payloads when available
- application logs
- failure details for failed tests

Open the report locally in a browser after the test run:

- Windows: double-click `report.html` for direct pytest runs, or open `test_runs/YYYY-MM-DD_HH-MM-SS/report.html` when using `python scripts/run_tests.py`
- macOS: open `report.html` in Finder or run `open report.html`, or open the timestamped report under `test_runs/YYYY-MM-DD_HH-MM-SS/`
- Mobile: open the file inside your terminal app or sync it to cloud storage and view it in a browser

## Final Zip Submission

Include the source tree and project files:

- `api/`
- `bl/`
- `models/`
- `utils/`
- `tests/`
- `scripts/`
- `main.py`
- `README.md`
- `requirements.txt`
- `pytest.ini`
- `.env.example` if present
- `.gitignore` if present

Exclude local/generated artifacts:

- virtual environments such as `.venv/`
- caches such as `__pycache__/`, `.pytest_cache/`, `.mypy_cache/`, `.ruff_cache/`
- generated logs
- old `report.html`
- old `test_runs/`
- coverage output such as `.coverage` and `htmlcov/`

## Coverage-Oriented Commands

These commands are useful for take-home assignment submission:

### Terminal coverage summary

```bash
python -m pytest -m "not live and not stress and not manual" --disable-results-email --cov=. --cov-report=term-missing
```

```powershell
python scripts/run_tests.py --coverage
```

To combine coverage with the debugging-oriented mock-data scenarios:

```powershell
python scripts/run_tests.py --coverage --mock-data-only
```

### HTML coverage report

```bash
python -m pytest -m "not live and not stress and not manual" --disable-results-email --cov=. --cov-report=html
```

With the helper runner, the HTML coverage report is stored under the timestamped run folder:

```powershell
python scripts/run_tests.py --coverage
```

### Coverage for one test layer

```bash
python -m pytest -m "unit and not live" --disable-results-email --cov=. --cov-report=term-missing
python -m pytest -m "integration and not live" --disable-results-email --cov=. --cov-report=term-missing
python -m pytest -m "e2e and not live and not manual" --disable-results-email --cov=. --cov-report=term-missing
```

## Key Improvements

- Replaced raw dictionaries with the `BTCPriceRecord` domain model.
- Added dependency injection for the client, file handler, logger, SMTP transport, and time provider.
- Moved API parsing responsibility out of the API client and into the service/model layers.
- Added explicit validation and meaningful exceptions for corrupted API data, invalid records, and file/email failures.
- Replaced `print`-driven flow with structured logging.
- Built a full unit/integration/e2e/stress test pyramid suitable for a QA automation assignment.
- Added self-contained HTML reporting plus linked JSON and log artifacts for reproducible evidence.
- Added timestamped per-run artifact folders through a cross-platform Python helper script.

## Common Commands

```bash
python main.py --duration 1 --interval 5
python -m pytest -m "not live and not stress and not manual" --disable-results-email
python -m pytest -m "unit and not live" --disable-results-email
python -m pytest -m "integration and not live" --disable-results-email
python -m pytest -m "e2e and not live and not manual" --disable-results-email
python -m pytest -m "live and live_api" --disable-results-email
python -m pytest -m stress --run-stress --disable-results-email
python -m pytest -m "not live and not stress and not manual" --disable-results-email --cov=. --cov-report=term-missing
python scripts/run_tests.py --coverage
python -m pytest -m mock_data --disable-results-email
python scripts/run_tests.py --mock-data-only
```

============================================================================================================================================



