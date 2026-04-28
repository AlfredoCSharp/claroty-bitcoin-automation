# Test Report: tests/live/test_bitcoin_service_live.py::test_live_service_fetches_price

- Test Type: live
- Outcome: passed

## Actions
Run BTCService.fetch_current_price() against the live API client.

## Expected Result
The service should return a positive float representing the current BTC spot price in USD.

## Actual Result
PASS: Verified expected result. The service should return a positive float representing the current BTC spot price in USD.

## Application Logs
```text
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.284 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-22T10:00:00+00:00', 'scheduled_at': '2026-04-22T10:00:00+00:00', 'collected_at': '2026-04-22T10:00:00+00:00', 'price_usd': 76304.705}
```