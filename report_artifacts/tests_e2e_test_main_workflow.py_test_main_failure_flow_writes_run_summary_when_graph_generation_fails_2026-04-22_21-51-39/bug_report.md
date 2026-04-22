# Test Report: tests/e2e/test_main_workflow.py::test_main_failure_flow_writes_run_summary_when_graph_generation_fails

- Test Type: mock_data
- Outcome: passed

## Actions
Run mock-data scenario for `tests/e2e/test_main_workflow.py::test_main_failure_flow_writes_run_summary_when_graph_generation_fails` to validate simulated edge cases or failure handling.

## Expected Result
The simulated scenario should produce the expected behavior, logs, or exception handling without calling the live API.

## Actual Result
PASS: The scenario passed and all assertions completed successfully.

## Application Logs
```text
INFO     btc_app.main:main.py:77 Starting BTC collection run
ERROR    btc_app.main:main.py:120 Run summary saved to tests\_tmp\dde4ac31-a7f8-4186-88d9-cf24fefe2aaf\btc_prices_graph_failure_run_summary.json
```