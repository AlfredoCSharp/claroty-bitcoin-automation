# Test Report: tests/unit/test_api_client.py::test_get_spot_price_payload_retries_on_server_error_then_fails

- Test Type: mock_data
- Outcome: passed

## Actions
Run mock-data scenario for `tests/unit/test_api_client.py::test_get_spot_price_payload_retries_on_server_error_then_fails` to validate simulated edge cases or failure handling.

## Expected Result
The simulated scenario should produce the expected behavior, logs, or exception handling without calling the live API.

## Actual Result
PASS: The scenario passed and all assertions completed successfully.

## Application Logs
```text
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2)
ERROR    btc_app.BTCClient:bitcoin_client.py:148 BTC API attempt 1 failed after 0.000 seconds with status 503: Failed to call BTC API: service unavailable
WARNING  btc_app.BTCClient:bitcoin_client.py:158 Retrying BTC API request in 1.00 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 2/2)
ERROR    btc_app.BTCClient:bitcoin_client.py:148 BTC API attempt 2 failed after 0.000 seconds with status 503: Failed to call BTC API: service unavailable
```