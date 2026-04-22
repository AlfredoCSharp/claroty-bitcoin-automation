# Test Report: tests/test_api_unit.py::test_api_client_raises_when_response_body_is_invalid_json

- Test Type: unit
- Outcome: passed

## Actions
Run isolated unit scenario for `tests/test_api_unit.py::test_api_client_raises_when_response_body_is_invalid_json` with mocked or dummy dependencies.

## Expected Result
The unit under test should return the expected result or raise the expected exception, and all assertions should pass.

## Actual Result
PASS: Verified expected result. The unit under test should return the expected result or raise the expected exception, and all assertions should pass.

## Application Logs
```text
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
ERROR    btc_app.BTCClient:bitcoin_client.py:149 BTC API attempt 1 failed after 0.000 seconds with status 200: BTC API returned invalid JSON
ERROR    btc_app.BTCClient:bitcoin_client.py:149 BTC API attempt 1 failed after 0.000 seconds with status 200: BTC API returned invalid JSON
```