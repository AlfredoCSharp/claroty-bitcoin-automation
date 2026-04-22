# Test Report: tests/unit/test_api_client.py::test_api_client_raises_error_when_response_body_is_not_valid_json

- Test Type: unit
- Outcome: passed

## Actions
Mock a successful HTTP response whose JSON parser raises a ValueError and execute BTCClient.get_spot_price_payload().

## Expected Result
The client should wrap the parsing failure in BTCClientError and log that the API returned invalid JSON.

## Actual Result
PASS: Verified expected result. The client should wrap the parsing failure in BTCClientError and log that the API returned invalid JSON.

## Application Logs
```text
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
ERROR    btc_app.BTCClient:bitcoin_client.py:149 BTC API attempt 1 failed after 0.000 seconds with status <Mock name='get().status_code' id='1797895092080'>: BTC API returned invalid JSON
ERROR    btc_app.BTCClient:bitcoin_client.py:149 BTC API attempt 1 failed after 0.000 seconds with status <Mock name='get().status_code' id='1797895092080'>: BTC API returned invalid JSON
ERROR    btc_app.BTCClient:bitcoin_client.py:166 Encountered a non-retryable BTC API error, aborting retries
ERROR    btc_app.BTCClient:bitcoin_client.py:166 Encountered a non-retryable BTC API error, aborting retries
```