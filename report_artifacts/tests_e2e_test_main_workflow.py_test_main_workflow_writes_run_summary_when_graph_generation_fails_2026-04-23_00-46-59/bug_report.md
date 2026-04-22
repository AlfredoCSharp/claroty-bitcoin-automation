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
INFO     btc_app.main:main.py:124 Starting BTC collection run
ERROR    btc_app.main:main.py:185 Run summary saved to tests\_tmp\3f5b0560-a5b5-4a23-884a-7f6d6ee9b782\btc_prices_graph_failure_run_summary.json
```