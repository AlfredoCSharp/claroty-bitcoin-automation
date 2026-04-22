# Test Report: tests/unit/test_btc_price_record.py::test_domain_record_rejects_api_payloads_missing_data_object

- Test Type: unit
- Outcome: passed

## Actions
Call BTCPriceRecord.from_api_payload() with a payload that does not contain the expected data object.

## Expected Result
The model should raise BTCPriceRecordValidationError indicating that a valid data object is missing.

## Actual Result
PASS: Verified expected result. The model should raise BTCPriceRecordValidationError indicating that a valid data object is missing.

## Application Logs
```text
No application logs were emitted during this test.
```