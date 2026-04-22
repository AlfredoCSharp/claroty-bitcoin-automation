# Test Report: tests/unit/test_btc_price_record.py::test_domain_record_rejects_invalid_timestamp_strings_from_dict_data

- Test Type: unit
- Outcome: passed

## Actions
Call BTCPriceRecord.from_dict() with a malformed timestamp string.

## Expected Result
The model should raise BTCPriceRecordValidationError indicating the timestamp is invalid.

## Actual Result
PASS: Verified expected result. The model should raise BTCPriceRecordValidationError indicating the timestamp is invalid.

## Application Logs
```text
No application logs were emitted during this test.
```