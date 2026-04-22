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
INFO     btc_app.main:main.py:134 Starting BTC collection run
INFO     btc_app.main:main.py:87 Starting collection loop for 60.00 seconds with interval 0.00 seconds
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status <Mock name='mock.status_code' id='1797895819952'> in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-22T13:00:00+03:00', 'scheduled_at': '2026-04-22T13:00:00+03:00', 'collected_at': '2026-04-23T02:30:57+03:00', 'price_usd': 50000.12}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\8e27d45c-9c6c-4f5f-b32e-a5900ac0e424\btc_prices_graph_failure.json
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: tests\_tmp\8e27d45c-9c6c-4f5f-b32e-a5900ac0e424\btc_prices_graph_failure.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 1 BTC records to tests\_tmp\8e27d45c-9c6c-4f5f-b32e-a5900ac0e424\btc_prices_graph_failure.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\8e27d45c-9c6c-4f5f-b32e-a5900ac0e424\btc_prices_graph_failure.json
INFO     btc_app.main:main.py:97 Collected BTC record: {'timestamp': '2026-04-22T13:00:00+03:00', 'scheduled_at': '2026-04-22T13:00:00+03:00', 'collected_at': '2026-04-23T02:30:57+03:00', 'price_usd': 50000.12}
INFO     btc_app.main:main.py:103 Completed collection loop with 1 record(s)
INFO     btc_app.main:main.py:153 Generating graph from tests\_tmp\8e27d45c-9c6c-4f5f-b32e-a5900ac0e424\btc_prices_graph_failure.json
INFO     btc_app.main:main.py:184 Writing failed run summary for output tests\_tmp\8e27d45c-9c6c-4f5f-b32e-a5900ac0e424\btc_prices_graph_failure.json
ERROR    btc_app.main:main.py:198 Run summary saved to tests\_tmp\8e27d45c-9c6c-4f5f-b32e-a5900ac0e424\btc_prices_graph_failure_run_summary.json
```