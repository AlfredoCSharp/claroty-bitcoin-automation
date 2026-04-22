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

Create a `.env` file in the project root when email delivery is required:

```env
EMAIL_SENDER=your_email@example.com
EMAIL_PASSWORD=your_app_password
EMAIL_RECEIVER=recipient@example.com
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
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

- The API layer requests the latest BTC price from Coinbase.
- The service layer converts the payload into a `BTCPriceRecord`.
- The run is saved into a new timestamped JSON file such as `btc_prices_2026-04-22_09-36-46.json`.
- A graph image is generated as `btc_graph.png`.
- A graph metadata file is generated as `btc_graph.meta.json`.
- A run summary manifest is generated as `btc_prices_..._run_summary.json`.
- A report email is sent if SMTP settings are configured correctly.
- Logs are written to `logs/app.log`.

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
- `tests/stress`: opt-in repeated local workload tests for collection, persistence, and graph generation

Mock-data tests are still kept for debugging and failure-path simulation, and they run by default alongside the live-path tests so positive and negative flows are both exercised in normal test runs.

This gives fast feedback at the bottom, stronger component confidence in the middle, and realistic workflow coverage at the top.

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
- Email configuration, login failure, and send failure scenarios
- Collection loop behavior
- Real local integration between service, file handling, and graph creation
- End-to-end workflow success and failure paths, including run summary generation
- Opt-in stress validation for repeated collection, file writes, and graph generation

Note:

- Not every unit test needs the live API. Purely local units such as the domain model, file handling, graph generation, and email composition still test local behavior directly.
- The live-API tests preflight against Coinbase and skip cleanly if the network is unavailable.
- Real SMTP delivery is still not used in the automated test suite. Email sending remains controlled in tests to avoid accidental mail delivery during repeated runs.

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
