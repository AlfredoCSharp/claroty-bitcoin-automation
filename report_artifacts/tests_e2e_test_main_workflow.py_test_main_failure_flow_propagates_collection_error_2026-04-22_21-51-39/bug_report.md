# Test Report: tests/e2e/test_main_workflow.py::test_main_failure_flow_propagates_collection_error

- Test Type: mock_data
- Outcome: passed

## Actions
Run mock-data scenario for `tests/e2e/test_main_workflow.py::test_main_failure_flow_propagates_collection_error` to validate simulated edge cases or failure handling.

## Expected Result
The simulated scenario should produce the expected behavior, logs, or exception handling without calling the live API.

## Actual Result
PASS: The scenario passed and all assertions completed successfully.

## Application Logs
```text
INFO     btc_app.main:main.py:77 Starting BTC collection run
INFO     btc_app.BTCService:bitcoin_service.py:41 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3)
ERROR    btc_app.BTCClient:bitcoin_client.py:148 BTC API attempt 1 failed after 0.000 seconds with status None: Failed to call BTC API: network down
WARNING  btc_app.BTCClient:bitcoin_client.py:158 Retrying BTC API request in 2.03 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 2/3)
ERROR    btc_app.BTCClient:bitcoin_client.py:148 BTC API attempt 2 failed after 0.000 seconds with status None: Failed to call BTC API: network down
WARNING  btc_app.BTCClient:bitcoin_client.py:158 Retrying BTC API request in 4.14 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 3/3)
ERROR    btc_app.BTCClient:bitcoin_client.py:148 BTC API attempt 3 failed after 0.000 seconds with status None: Failed to call BTC API: network down
ERROR    btc_app.main:main.py:120 Run summary saved to tests\_tmp\b43b4282-e1f1-45ba-b7bd-8c789d701bc9\btc_prices_failure_run_summary.json
```