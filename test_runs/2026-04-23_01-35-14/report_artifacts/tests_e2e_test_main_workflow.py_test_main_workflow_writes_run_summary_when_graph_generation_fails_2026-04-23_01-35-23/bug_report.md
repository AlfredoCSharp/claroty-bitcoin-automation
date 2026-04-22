# Test Report: tests/e2e/test_main_workflow.py::test_main_workflow_writes_run_summary_when_graph_generation_fails

- Test Type: e2e
- Outcome: passed

## Actions
Run main.main() with successful collection data but replace the graph generator with a failing implementation.

## Expected Result
The workflow should raise the graph-generation error and still persist the run summary artifact.

## Actual Result
PASS: Verified expected result. The workflow should raise the graph-generation error and still persist the run summary artifact.

## Application Logs
```text
INFO     btc_app.main:main.py:130 Starting BTC collection run
INFO     btc_app.main:main.py:84 Starting collection loop for 60.00 seconds with interval 0.00 seconds
INFO     btc_app.main:main.py:99 Completed collection loop with 0 record(s)
INFO     btc_app.main:main.py:149 Generating graph from E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_main_workflow_writes_run_summary_when_graph_generation_fails\btc_prices_graph_failure.json
INFO     btc_app.main:main.py:180 Writing failed run summary for output E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_main_workflow_writes_run_summary_when_graph_generation_fails\btc_prices_graph_failure.json
ERROR    btc_app.main:main.py:194 Run summary saved to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_main_workflow_writes_run_summary_when_graph_generation_fails\btc_prices_graph_failure_run_summary.json
```