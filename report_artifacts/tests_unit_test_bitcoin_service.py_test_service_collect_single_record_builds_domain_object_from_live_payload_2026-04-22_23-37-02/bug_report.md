# Test Report: tests/unit/test_bitcoin_service.py::test_service_collect_single_record_builds_domain_object_from_live_payload

- Test Type: unit
- Outcome: passed

## Actions
Run BTCService.collect_single_record() with the real API client and a fixed clock so the returned record can be validated deterministically.

## Expected Result
The service should return a BTCPriceRecord with the fixed timestamp and a positive price aligned with the live Coinbase amount.

## Actual Result
PASS: Verified expected result. The service should return a BTCPriceRecord with the fixed timestamp and a positive price aligned with the live Coinbase amount. Attached response data or generated artifacts are available for review.

## Application Logs
```text
INFO     btc_app.BTCService:bitcoin_service.py:41 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:41 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2)
ERROR    btc_app.BTCClient:bitcoin_client.py:148 BTC API attempt 1 failed after 11.272 seconds with status None: Failed to call BTC API: HTTPSConnectionPool(host='api.coinbase.com', port=443): Read timed out. (read timeout=10)
ERROR    btc_app.BTCClient:bitcoin_client.py:148 BTC API attempt 1 failed after 11.272 seconds with status None: Failed to call BTC API: HTTPSConnectionPool(host='api.coinbase.com', port=443): Read timed out. (read timeout=10)
WARNING  btc_app.BTCClient:bitcoin_client.py:158 Retrying BTC API request in 1.23 seconds
WARNING  btc_app.BTCClient:bitcoin_client.py:158 Retrying BTC API request in 1.23 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 2/2)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 2/2)
INFO     btc_app.BTCClient:bitcoin_client.py:140 Received BTC API response successfully with status 200 in 0.331 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:140 Received BTC API response successfully with status 200 in 0.331 seconds
INFO     btc_app.BTCService:bitcoin_service.py:49 Created BTC record: {'timestamp': '2026-04-22T10:00:00+00:00', 'price_usd': 78574.045}
INFO     btc_app.BTCService:bitcoin_service.py:49 Created BTC record: {'timestamp': '2026-04-22T10:00:00+00:00', 'price_usd': 78574.045}
```

## Request JSON
```json
{
    "service_action": "collect_single_record"
}
```

## Response JSON
```json
{
    "price_usd": 78574.045,
    "timestamp": "2026-04-22T10:00:00+00:00"
}
```