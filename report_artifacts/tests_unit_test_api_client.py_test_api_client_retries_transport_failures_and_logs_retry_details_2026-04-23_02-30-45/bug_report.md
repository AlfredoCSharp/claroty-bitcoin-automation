# Test Report: tests/unit/test_api_client.py::test_api_client_retries_transport_failures_and_logs_retry_details

- Test Type: unit
- Outcome: passed

## Actions
Simulate repeated request transport failures and run BTCClient with two retry attempts enabled.

## Expected Result
The client should raise BTCClientError after the final retry, log the connection failure, and log the retry delay message.

## Actual Result
PASS: Verified expected result. The client should raise BTCClientError after the final retry, log the connection failure, and log the retry delay message.

## Application Logs
```text
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
ERROR    btc_app.BTCClient:bitcoin_client.py:149 BTC API attempt 1 failed after 0.000 seconds with status None: Failed to call BTC API: connection failed
ERROR    btc_app.BTCClient:bitcoin_client.py:149 BTC API attempt 1 failed after 0.000 seconds with status None: Failed to call BTC API: connection failed
WARNING  btc_app.BTCClient:bitcoin_client.py:159 Retrying BTC API request in 0.00 seconds
WARNING  btc_app.BTCClient:bitcoin_client.py:159 Retrying BTC API request in 0.00 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 2/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 2/2, timeout=10s)
ERROR    btc_app.BTCClient:bitcoin_client.py:149 BTC API attempt 2 failed after 0.000 seconds with status None: Failed to call BTC API: connection failed
ERROR    btc_app.BTCClient:bitcoin_client.py:149 BTC API attempt 2 failed after 0.000 seconds with status None: Failed to call BTC API: connection failed
```