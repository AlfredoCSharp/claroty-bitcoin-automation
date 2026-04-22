# Test Report: tests/unit/test_api_client.py::test_api_client_retries_rate_limited_requests_and_returns_recovered_payload

- Test Type: unit
- Outcome: passed

## Actions
Simulate an HTTP 429 rate-limit error followed by a successful API response using an injected session object.

## Expected Result
The client should retry once, sleep for the configured delay, return the recovered payload, and store a successful last request trace.

## Actual Result
PASS: Verified expected result. The client should retry once, sleep for the configured delay, return the recovered payload, and store a successful last request trace.

## Application Logs
```text
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
ERROR    btc_app.BTCClient:bitcoin_client.py:149 BTC API attempt 1 failed after 0.000 seconds with status 429: Failed to call BTC API: rate limited
ERROR    btc_app.BTCClient:bitcoin_client.py:149 BTC API attempt 1 failed after 0.000 seconds with status 429: Failed to call BTC API: rate limited
WARNING  btc_app.BTCClient:bitcoin_client.py:159 Retrying BTC API request in 1.00 seconds
WARNING  btc_app.BTCClient:bitcoin_client.py:159 Retrying BTC API request in 1.00 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 2/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 2/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
```