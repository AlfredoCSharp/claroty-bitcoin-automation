# Test Report: tests/e2e/test_main_workflow.py::test_main_collection_failure_summary

- Test Type: e2e
- Outcome: passed

## Actions
Run main.main() while the API request layer raises a network exception during collection.

## Expected Result
The workflow should raise BTCServiceError and still write the run summary artifact for troubleshooting.

## Actual Result
PASS: Verified expected result. The workflow should raise BTCServiceError and still write the run summary artifact for troubleshooting.

## Application Logs
```text
INFO     btc_app.main:main.py:138 Starting BTC collection run in test_runs\2026-04-27_21-29-03\generated\tests_e2e_test_main_workflow.py_test_main_collection_failure_summary\test_runs\2026-04-22_10-00-00
INFO     btc_app.main:main.py:89 Starting collection loop for 60.00 seconds with interval 0.00 seconds
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3, timeout=10s)
ERROR    btc_app.BTCClient:bitcoin_client.py:149 BTC API attempt 1 failed after 0.000 seconds with status None: Failed to call BTC API: network down
WARNING  btc_app.BTCClient:bitcoin_client.py:159 Retrying BTC API request in 2.21 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 2/3, timeout=10s)
ERROR    btc_app.BTCClient:bitcoin_client.py:149 BTC API attempt 2 failed after 0.000 seconds with status None: Failed to call BTC API: network down
WARNING  btc_app.BTCClient:bitcoin_client.py:159 Retrying BTC API request in 4.02 seconds
INFO     btc_app:conftest.py:165 Collecting BTC sample for pytest session artifacts
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=5s)
ERROR    btc_app.BTCClient:bitcoin_client.py:149 BTC API attempt 1 failed after 0.000 seconds with status None: Failed to call BTC API: network down
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 3/3, timeout=10s)
ERROR    btc_app.BTCClient:bitcoin_client.py:149 BTC API attempt 3 failed after 0.000 seconds with status None: Failed to call BTC API: network down
INFO     btc_app.main:main.py:189 Writing failed run summary for output test_runs\2026-04-27_21-29-03\generated\tests_e2e_test_main_workflow.py_test_main_collection_failure_summary\test_runs\2026-04-22_10-00-00\btc_prices_failure.json
ERROR    btc_app.main:main.py:203 Run summary saved to test_runs\2026-04-27_21-29-03\generated\tests_e2e_test_main_workflow.py_test_main_collection_failure_summary\test_runs\2026-04-22_10-00-00\btc_prices_failure_run_summary.json
```