# Test Report: tests/e2e/test_main_workflow.py::test_main_workflow_writes_run_summary_when_collection_fails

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
INFO     btc_app.main:main.py:130 Starting BTC collection run
INFO     btc_app.main:main.py:84 Starting collection loop for 60.00 seconds with interval 0.00 seconds
INFO     btc_app.BTCService:bitcoin_service.py:41 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3, timeout=10s)
ERROR    btc_app.BTCClient:bitcoin_client.py:149 BTC API attempt 1 failed after 0.000 seconds with status None: Failed to call BTC API: network down
WARNING  btc_app.BTCClient:bitcoin_client.py:159 Retrying BTC API request in 2.18 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 2/3, timeout=10s)
ERROR    btc_app.BTCClient:bitcoin_client.py:149 BTC API attempt 2 failed after 0.000 seconds with status None: Failed to call BTC API: network down
WARNING  btc_app.BTCClient:bitcoin_client.py:159 Retrying BTC API request in 4.01 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 3/3, timeout=10s)
ERROR    btc_app.BTCClient:bitcoin_client.py:149 BTC API attempt 3 failed after 0.000 seconds with status None: Failed to call BTC API: network down
INFO     btc_app.main:main.py:180 Writing failed run summary for output E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_main_workflow_writes_run_summary_when_collection_fails\btc_prices_failure.json
ERROR    btc_app.main:main.py:194 Run summary saved to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_main_workflow_writes_run_summary_when_collection_fails\btc_prices_failure_run_summary.json
```