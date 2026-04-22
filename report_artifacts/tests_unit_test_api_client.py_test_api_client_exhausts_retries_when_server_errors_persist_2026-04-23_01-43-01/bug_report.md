# Test Report: tests/unit/test_api_client.py::test_api_client_exhausts_retries_when_server_errors_persist

- Test Type: unit
- Outcome: passed

## Actions
Simulate repeated HTTP 503 server errors so every retry attempt fails.

## Expected Result
The client should sleep once, raise BTCClientError after the final attempt, and retain the last failed request trace with status code 503.

## Actual Result
PASS: Verified expected result. The client should sleep once, raise BTCClientError after the final attempt, and retain the last failed request trace with status code 503.

## Application Logs
```text
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
ERROR    btc_app.BTCClient:bitcoin_client.py:149 BTC API attempt 1 failed after 0.000 seconds with status 503: Failed to call BTC API: service unavailable
ERROR    btc_app.BTCClient:bitcoin_client.py:149 BTC API attempt 1 failed after 0.000 seconds with status 503: Failed to call BTC API: service unavailable
WARNING  btc_app.BTCClient:bitcoin_client.py:159 Retrying BTC API request in 1.00 seconds
WARNING  btc_app.BTCClient:bitcoin_client.py:159 Retrying BTC API request in 1.00 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 2/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 2/2, timeout=10s)
ERROR    btc_app.BTCClient:bitcoin_client.py:149 BTC API attempt 2 failed after 0.000 seconds with status 503: Failed to call BTC API: service unavailable
ERROR    btc_app.BTCClient:bitcoin_client.py:149 BTC API attempt 2 failed after 0.000 seconds with status 503: Failed to call BTC API: service unavailable
```