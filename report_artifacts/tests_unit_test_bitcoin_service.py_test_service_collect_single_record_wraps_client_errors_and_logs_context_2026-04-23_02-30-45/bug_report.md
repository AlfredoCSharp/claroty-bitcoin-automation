# Test Report: tests/unit/test_bitcoin_service.py::test_service_collect_single_record_wraps_client_errors_and_logs_context

- Test Type: unit
- Outcome: passed

## Actions
Force BTCClient.get_spot_price_payload() to raise BTCClientError and call BTCService.collect_single_record().

## Expected Result
The service should log the collection attempt and raise BTCServiceError with the wrapped failure context.

## Actual Result
PASS: Verified expected result. The service should log the collection attempt and raise BTCServiceError with the wrapped failure context.

## Application Logs
```text
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
```