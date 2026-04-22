# Test Report: tests/unit/test_api_client.py::test_api_client_raises_error_when_coinbase_payload_type_is_unexpected

- Test Type: unit
- Outcome: passed

## Actions
Mock a successful HTTP response that returns a list instead of the expected dictionary payload.

## Expected Result
The client should raise BTCClientError and log that the payload type is unexpected.

## Actual Result
PASS: Verified expected result. The client should raise BTCClientError and log that the payload type is unexpected.

## Application Logs
```text
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
ERROR    btc_app.BTCClient:bitcoin_client.py:149 BTC API attempt 1 failed after 0.000 seconds with status <Mock name='get().status_code' id='2282982403984'>: BTC API returned an unexpected payload type
ERROR    btc_app.BTCClient:bitcoin_client.py:149 BTC API attempt 1 failed after 0.000 seconds with status <Mock name='get().status_code' id='2282982403984'>: BTC API returned an unexpected payload type
ERROR    btc_app.BTCClient:bitcoin_client.py:166 Encountered a non-retryable BTC API error, aborting retries
ERROR    btc_app.BTCClient:bitcoin_client.py:166 Encountered a non-retryable BTC API error, aborting retries
```