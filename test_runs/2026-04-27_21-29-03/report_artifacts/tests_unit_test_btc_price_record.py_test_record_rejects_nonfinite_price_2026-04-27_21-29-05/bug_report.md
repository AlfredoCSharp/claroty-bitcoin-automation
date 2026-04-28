# Test Report: tests/unit/test_btc_price_record.py::test_record_rejects_nonfinite_price

- Test Type: unit
- Outcome: passed

## Actions
Instantiate a BTCPriceRecord with a non-finite floating-point value such as NaN.

## Expected Result
The model should raise BTCPriceRecordValidationError because prices must be positive and finite.

## Actual Result
PASS: Verified expected result. The model should raise BTCPriceRecordValidationError because prices must be positive and finite.

## Application Logs
```text
No application logs were emitted during this test.
```