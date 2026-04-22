# Test Report: tests/unit/test_btc_price_record.py::test_domain_record_rejects_naive_timestamps_without_timezone

- Test Type: unit
- Outcome: passed

## Actions
Instantiate a BTCPriceRecord with a naive datetime that has no timezone attached.

## Expected Result
The model should raise BTCPriceRecordValidationError indicating timezone-aware timestamps are required.

## Actual Result
PASS: Verified expected result. The model should raise BTCPriceRecordValidationError indicating timezone-aware timestamps are required.

## Application Logs
```text
No application logs were emitted during this test.
```