# Test Report: tests/unit/test_bitcoin_service.py::test_service_save_record_appends_a_new_domain_record_to_existing_history

- Test Type: unit
- Outcome: passed

## Actions
Load one existing BTCPriceRecord from the file handler mock and save a second valid BTCPriceRecord through BTCService.save_record().

## Expected Result
The service should persist both records in order and call save_records() exactly once.

## Actual Result
PASS: Verified expected result. The service should persist both records in order and call save_records() exactly once.

## Application Logs
```text
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to <Mock name='mock.output_path' id='1797895818608'>
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to <Mock name='mock.output_path' id='1797895818608'>
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to <Mock name='mock.output_path' id='1797895818608'>
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to <Mock name='mock.output_path' id='1797895818608'>
```