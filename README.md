# Claroty Bitcoin Automation

## Overview

This project collects Bitcoin spot-price data from Coinbase, converts each sample into a validated domain object, stores per-run JSON output, generates a graph, and emails a report.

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
- A report email is sent if SMTP settings are configured correctly.
- Logs are written to `logs/app.log`.

## Output Files

- `btc_prices_YYYY-MM-DD_HH-MM-SS.json`: Raw persisted samples for a single run
- `btc_graph.png`: Graph generated from the current run output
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

- `tests/unit`: fast isolated tests using mocks, dummies, and focused failure-path coverage
- `tests/integration`: local component collaboration using real files and real internal interactions
- `tests/e2e`: full workflow execution through `main(argv=...)`, mocking only external boundaries such as HTTP, SMTP, and sleep
- `tests/stress`: opt-in repeated local workload tests for collection, persistence, and graph generation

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

## Run Tests

### Run the full suite

```bash
python -m pytest
```

```powershell
python scripts/run_tests.py
```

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

- API happy paths, retries, invalid JSON, and unexpected payloads
- Domain model validation and serialization
- Service logic and interaction with persistence
- File persistence and corrupted JSON scenarios
- Graph generation edge cases and record normalization
- Email delivery with mocked SMTP
- Collection loop behavior
- Real local integration between service, file handling, and graph creation
- End-to-end workflow success and failure paths
- Opt-in stress validation for repeated collection, file writes, and graph generation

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
- Links to saved application log artifacts per test
- Actions, expected result, actual result, and application logs for every expanded test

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
```
