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
INFO     btc_app.main:main.py:134 Starting BTC collection run
INFO     btc_app.main:main.py:87 Starting collection loop for 60.00 seconds with interval 0.00 seconds
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3, timeout=10s)
ERROR    btc_app.BTCClient:bitcoin_client.py:149 BTC API attempt 1 failed after 0.000 seconds with status None: Failed to call BTC API: network down
WARNING  btc_app.BTCClient:bitcoin_client.py:159 Retrying BTC API request in 2.22 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 2/3, timeout=10s)
ERROR    btc_app.BTCClient:bitcoin_client.py:149 BTC API attempt 2 failed after 0.000 seconds with status None: Failed to call BTC API: network down
WARNING  btc_app.BTCClient:bitcoin_client.py:159 Retrying BTC API request in 4.02 seconds
INFO     btc_app:conftest.py:111 Collecting BTC sample for pytest session artifacts
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=5s)
ERROR    btc_app.BTCClient:bitcoin_client.py:149 BTC API attempt 1 failed after 0.000 seconds with status None: Failed to call BTC API: network down
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 3/3, timeout=10s)
ERROR    btc_app.BTCClient:bitcoin_client.py:149 BTC API attempt 3 failed after 0.000 seconds with status None: Failed to call BTC API: network down
INFO     btc_app.main:main.py:184 Writing failed run summary for output tests\_tmp\c914bb72-a10e-4954-aab4-4747fd7015d3\btc_prices_failure.json
ERROR    btc_app.main:main.py:198 Run summary saved to tests\_tmp\c914bb72-a10e-4954-aab4-4747fd7015d3\btc_prices_failure_run_summary.json
```