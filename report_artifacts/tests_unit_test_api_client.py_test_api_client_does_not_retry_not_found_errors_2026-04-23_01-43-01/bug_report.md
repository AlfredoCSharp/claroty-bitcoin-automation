# Test Report: tests/unit/test_api_client.py::test_api_client_does_not_retry_not_found_errors

- Test Type: unit
- Outcome: passed

## Actions
Simulate a 404 HTTP error from the session layer and run the API client with multiple retries configured.

## Expected Result
The client should fail immediately with BTCClientError, avoid sleeping, and log that the error is non-retryable.

## Actual Result
PASS: Verified expected result. The client should fail immediately with BTCClientError, avoid sleeping, and log that the error is non-retryable.

## Application Logs
```text
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3, timeout=10s)
ERROR    btc_app.BTCClient:bitcoin_client.py:149 BTC API attempt 1 failed after 0.000 seconds with status 404: Failed to call BTC API: not found
ERROR    btc_app.BTCClient:bitcoin_client.py:149 BTC API attempt 1 failed after 0.000 seconds with status 404: Failed to call BTC API: not found
ERROR    btc_app.BTCClient:bitcoin_client.py:166 Encountered a non-retryable BTC API error, aborting retries
ERROR    btc_app.BTCClient:bitcoin_client.py:166 Encountered a non-retryable BTC API error, aborting retries
```