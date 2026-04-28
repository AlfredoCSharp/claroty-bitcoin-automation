# Test Report: tests/e2e/test_main_workflow.py::test_main_graph_failure_summary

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
INFO     btc_app.main:main.py:138 Starting BTC collection run in test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_main_graph_failure_summary\test_runs\2026-04-22_10-00-00
INFO     btc_app.main:main.py:89 Starting collection loop for 60.00 seconds with interval 0.00 seconds
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status <Mock name='mock.status_code' id='1929574070800'> in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-22T13:00:00+03:00', 'scheduled_at': '2026-04-22T13:00:00+03:00', 'collected_at': '2026-04-28T15:40:32+03:00', 'price_usd': 50000.12}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_main_graph_failure_summary\test_runs\2026-04-22_10-00-00\btc_prices_graph_failure.json
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_main_graph_failure_summary\test_runs\2026-04-22_10-00-00\btc_prices_graph_failure.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 1 BTC records to test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_main_graph_failure_summary\test_runs\2026-04-22_10-00-00\btc_prices_graph_failure.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_main_graph_failure_summary\test_runs\2026-04-22_10-00-00\btc_prices_graph_failure.json
INFO     btc_app.main:main.py:99 Collected BTC record: {'timestamp': '2026-04-22T13:00:00+03:00', 'scheduled_at': '2026-04-22T13:00:00+03:00', 'collected_at': '2026-04-28T15:40:32+03:00', 'price_usd': 50000.12}
INFO     btc_app.main:main.py:105 Completed collection loop with 1 record(s)
INFO     btc_app.main:main.py:158 Generating graph from test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_main_graph_failure_summary\test_runs\2026-04-22_10-00-00\btc_prices_graph_failure.json
INFO     btc_app.main:main.py:189 Writing failed run summary for output test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_main_graph_failure_summary\test_runs\2026-04-22_10-00-00\btc_prices_graph_failure.json
ERROR    btc_app.main:main.py:203 Run summary saved to test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_main_graph_failure_summary\test_runs\2026-04-22_10-00-00\btc_prices_graph_failure_run_summary.json
```