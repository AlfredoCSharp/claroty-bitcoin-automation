# Test Report: tests/live/test_bitcoin_service_live.py::test_live_service_collects_record

- Test Type: live
- Outcome: passed

## Actions
Run BTCService.collect_single_record() with the real API client and a fixed clock so the returned record can be validated deterministically.

## Expected Result
The service should return a BTCPriceRecord with the fixed timestamp and a positive live BTC price.

## Actual Result
PASS: Verified expected result. The service should return a BTCPriceRecord with the fixed timestamp and a positive live BTC price. Attached response data or generated artifacts are available for review.

## Application Logs
```text
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.285 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-22T10:00:00+00:00', 'scheduled_at': '2026-04-22T10:00:00+00:00', 'collected_at': '2026-04-22T10:00:00+00:00', 'price_usd': 76304.705}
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
    "price_usd": 76304.705,
    "scheduled_at": "2026-04-22T10:00:00+00:00",
    "timestamp": "2026-04-22T10:00:00+00:00"
}
```