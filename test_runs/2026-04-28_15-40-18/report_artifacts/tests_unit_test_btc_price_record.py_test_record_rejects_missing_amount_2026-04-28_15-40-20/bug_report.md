# Test Report: tests/unit/test_btc_price_record.py::test_record_rejects_missing_amount

- Test Type: unit
- Outcome: passed

## Actions
Call BTCPriceRecord.from_api_payload() with a payload whose data object does not include an amount field.

## Expected Result
The model should raise BTCPriceRecordValidationError describing the missing BTC price amount.

## Actual Result
PASS: Verified expected result. The model should raise BTCPriceRecordValidationError describing the missing BTC price amount.

## Application Logs
```text
No application logs were emitted during this test.
```