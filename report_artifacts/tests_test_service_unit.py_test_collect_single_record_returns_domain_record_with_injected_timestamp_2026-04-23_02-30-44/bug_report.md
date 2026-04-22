# Test Report: tests/test_service_unit.py::test_collect_single_record_returns_domain_record_with_injected_timestamp

- Test Type: unit
- Outcome: passed

## Actions
Run isolated unit scenario for `tests/test_service_unit.py::test_collect_single_record_returns_domain_record_with_injected_timestamp` with mocked or dummy dependencies.

## Expected Result
The unit under test should return the expected result or raise the expected exception, and all assertions should pass.

## Actual Result
PASS: Verified expected result. The unit under test should return the expected result or raise the expected exception, and all assertions should pass.

## Application Logs
```text
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-22T10:00:00+00:00', 'scheduled_at': '2026-04-22T10:00:00+00:00', 'collected_at': '2026-04-22T10:00:00+00:00', 'price_usd': 50000.12}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-22T10:00:00+00:00', 'scheduled_at': '2026-04-22T10:00:00+00:00', 'collected_at': '2026-04-22T10:00:00+00:00', 'price_usd': 50000.12}
```