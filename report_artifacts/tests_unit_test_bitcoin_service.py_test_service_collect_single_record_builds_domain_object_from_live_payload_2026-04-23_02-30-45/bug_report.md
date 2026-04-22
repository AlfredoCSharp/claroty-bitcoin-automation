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
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.416 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.416 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-22T10:00:00+00:00', 'scheduled_at': '2026-04-22T10:00:00+00:00', 'collected_at': '2026-04-22T10:00:00+00:00', 'price_usd': 78318.055}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-22T10:00:00+00:00', 'scheduled_at': '2026-04-22T10:00:00+00:00', 'collected_at': '2026-04-22T10:00:00+00:00', 'price_usd': 78318.055}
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
    "collected_at": "2026-04-22T10:00:00+00:00",
    "price_usd": 78318.055,
    "scheduled_at": "2026-04-22T10:00:00+00:00",
    "timestamp": "2026-04-22T10:00:00+00:00"
}
```