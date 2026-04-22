# Claroty Bitcoin Automation

## Overview

This project collects Bitcoin spot-price data from Coinbase, converts each sample into a validated domain object, stores per-run JSON output, generates a graph, and emails a report.

## Author

- Name: `<Your Name>`
- LinkedIn: `<https://www.linkedin.com/in/your-profile>`
- GitHub: `<https://github.com/your-username>`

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
|   |   |-- test_local_pipeline_integration.py
|   |   `-- test_service_file_handler_integration.py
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
|   `-- logger.py
|-- logs/
|   `-- app.log
|-- test_runs/
|-- main.py
|-- pytest.ini
|-- requirements.txt
`-- README.md
```

## Architecture

- `api/bitcoin_client.py`: Fetches raw JSON from Coinbase only.
- `models/btc_price_record.py`: Defines `BTCPriceRecord`, the validated domain model.
- `bl/bitcoin_service.py`: Converts raw API JSON into domain objects and coordinates persistence.
- `utils/file_handler.py`: Saves and loads `BTCPriceRecord` objects from JSON files.
- `utils/graph_generator.py`: Reads stored records and generates the PNG graph.
- `utils/email_sender.py`: Sends the final report email with the graph attached.
- `main.py`: Orchestrates the full workflow from the command line.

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

As of April 22, 2026, `python -m pytest` also sends a post-run results email when SMTP settings are configured, unless you explicitly disable it with:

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
- The run is saved into a new timestamped JSON file such as `btc_prices_2026-04-22_09-36-46.json`.
- A graph image is generated as `btc_graph.png`.
- A graph metadata file is generated as `btc_graph.meta.json`.
- A run summary manifest is generated as `btc_prices_..._run_summary.json`.
- A rich HTML report email is sent if SMTP settings are configured correctly.
- The email highlights the maximum Bitcoin price and shows the generated graph at the top of the message.
- Logs are written to `logs/app.log`.

If the email is not delivered:

- Verify that `EMAIL_PASSWORD` is a Gmail App Password rather than the normal Gmail sign-in password.
- Confirm that `EMAIL_SENDER` and `EMAIL_RECEIVER` are set to valid addresses.
- Check `logs/app.log` and the generated `*_run_summary.json` file for the exact SMTP error.

## Output Files

- `btc_prices_YYYY-MM-DD_HH-MM-SS.json`: Raw persisted samples for a single run
- `btc_graph.png`: Graph generated from the current run output
- `btc_graph.meta.json`: Metadata describing min/max/latest values and sample count
- `btc_prices_..._run_summary.json`: Structured success/failure summary for the run
- `logs/app.log`: Runtime logs
- `logs/pytest.log`: Detailed pytest log file
- `report.html`: Self-contained pytest HTML report

Each JSON entry looks like this:

```json
{
  "timestamp": "2026-04-22T09:36:46+03:00",
  "price_usd": 50000.12
}
```

## Test Strategy

The project uses a test pyramid:

- `tests/unit`: focused tests for individual modules; API-facing unit tests use the live Coinbase API by default
- `tests/integration`: local component collaboration using real files and real internal interactions, with live Coinbase data for API-facing paths
- `tests/e2e`: full workflow execution through `main(argv=...)`, using the live Coinbase API by default
- `tests/test_smoke.py`: fast, high-signal smoke coverage using the real Coinbase API plus local persistence/graph generation
- `tests/test_e2e_manual.py`: explicit manual end-to-end coverage for the real production-like workflow
- `tests/stress`: opt-in repeated local workload tests for collection, persistence, and graph generation

Mock-data tests are still kept for debugging and failure-path simulation, and they run by default alongside the live-path tests so positive and negative flows are both exercised in normal test runs.

This gives fast feedback at the bottom, stronger component confidence in the middle, and realistic workflow coverage at the top.

The assignment-oriented root test files are:

- `tests/test_api_unit.py`
- `tests/test_api_integration.py`
- `tests/test_service_unit.py`
- `tests/test_file_handler_unit.py`
- `tests/test_graph_unit.py`
- `tests/test_email_integration.py`
- `tests/test_smoke.py`
- `tests/test_e2e_manual.py`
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

### Run the full suite

```bash
python -m pytest
```

```powershell
python scripts/run_tests.py
```

By default, the API-facing tests in the suite call the real Coinbase BTC spot-price endpoint.
When SMTP settings are configured, the test run also emails the results summary, plus the generated report artifacts, to `EMAIL_RECEIVER`.

### Recommended daily-development run

```bash
pytest -v -m "not integration and not e2e and not manual"
```

### Run only integration tests

```bash
pytest -v -m integration
```

### Run smoke coverage

```bash
pytest -v -m smoke
```

### Run explicit manual E2E coverage

```bash
pytest -v -m "e2e and manual" -s
```

Manual tests are skipped unless they are explicitly selected with the `manual` marker, a manual test path, or `--run-manual`.

### Run the configurable live assignment workflow test

This is the customer-facing live API scenario that:

- calls `https://api.coinbase.com/v2/prices/BTC-USD/spot`
- extracts the current Bitcoin price in USD
- saves each sample to JSON at the selected interval
- generates the BPI graph after the run finishes
- validates that the rich HTML email report includes the max Bitcoin price and generated graph

Run the exact one-hour workflow:

```powershell
python scripts/run_tests.py --live-assignment-test --live-workflow-duration-seconds 3600 --live-workflow-interval-seconds 60
```

Run a shorter live verification for 90 seconds:

```powershell
python scripts/run_tests.py --live-assignment-test --live-workflow-duration-seconds 90 --live-workflow-interval-seconds 30
```

Run the same test directly with pytest:

```powershell
python -m pytest tests/e2e/test_main_workflow.py::test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email --live-workflow-duration-seconds 3600 --live-workflow-interval-seconds 60
```

You can set the duration to any number of seconds, from short smoke checks to multi-day runs.

### Run only unit tests

```bash
python -m pytest -m unit
```

```powershell
python scripts/run_tests.py --layer unit
```

### Run only integration tests

```bash
python -m pytest -m integration
```

```powershell
python scripts/run_tests.py --layer integration
```

### Run only end-to-end tests

```bash
python -m pytest -m e2e
```

### Run only manual tests explicitly

```bash
python -m pytest -m manual --run-manual -s
```

```powershell
python scripts/run_tests.py --layer e2e
```

### Run only stress tests

```bash
python -m pytest --run-stress -m stress
```

```powershell
python scripts/run_tests.py --layer stress
```

### Run mock-data tests explicitly by marker

```bash
python -m pytest -m mock_data
```

```powershell
python scripts/run_tests.py --mock-data-only
```

These tests simulate API failures, invalid JSON, retry conditions, and other edge cases that cannot be reproduced reliably with the live API.

### Run a specific test file

```powershell
python scripts/run_tests.py --file tests/unit/test_api_client.py
```

### Run a specific test function

```powershell
python scripts/run_tests.py --file tests/e2e/test_main_workflow.py --function test_main_success_flow_uses_real_local_files_and_graphs
```

### Run tests by keyword

```powershell
python scripts/run_tests.py --keyword graph
```

### Run with coverage

```powershell
python scripts/run_tests.py --coverage
```

### Run with artifact folder enabled

```powershell
python scripts/run_tests.py
```

### Control iterations, duration, and sleep for configurable tests

```powershell
python scripts/run_tests.py --layer stress --test-iterations 25 --test-duration-seconds 2 --test-sleep-interval 0.01
```

The same settings can also be provided through environment variables:

```powershell
$env:TEST_ITERATIONS="25"
$env:TEST_DURATION_SECONDS="2"
$env:TEST_SLEEP_INTERVAL="0.01"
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
- Real SMTP delivery is still not used in the automated test suite. Email sending remains controlled in tests to avoid accidental mail delivery during repeated runs.
- Real email delivery is available in the application run path through `python main.py ...`, using the values from `.env`.
- Real pytest run-summary email delivery is available in the direct `python -m pytest` path, using the same `.env` SMTP settings, unless you disable it.

## HTML Test Report

Running `python -m pytest` automatically generates `report.html` because `pytest.ini` enables:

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

- Windows: double-click `report.html`
- macOS: open `report.html` in Finder or run `open report.html`
- Mobile: open the file inside your terminal app or sync it to cloud storage and view it in a browser

## Coverage-Oriented Commands

These commands are useful for take-home assignment submission:

### Terminal coverage summary

```bash
python -m pytest --cov=. --cov-report=term-missing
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
python -m pytest --cov=. --cov-report=html
```

With the helper runner, the HTML coverage report is stored under the timestamped run folder:

```powershell
python scripts/run_tests.py --coverage
```

### Coverage for one test layer

```bash
python -m pytest -m unit --cov=. --cov-report=term-missing
python -m pytest -m integration --cov=. --cov-report=term-missing
python -m pytest -m e2e --cov=. --cov-report=term-missing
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
python -m pytest
python -m pytest -m unit
python -m pytest -m integration
python -m pytest -m e2e
python -m pytest --run-stress -m stress
python -m pytest --cov=. --cov-report=term-missing
python scripts/run_tests.py --coverage
python -m pytest -m mock_data
python scripts/run_tests.py --mock-data-only
```
