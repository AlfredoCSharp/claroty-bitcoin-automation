# Test Report: tests/unit/test_btc_price_record.py::test_record_rejects_nonpositive_price

- Test Type: unit
- Outcome: passed

## Actions
Instantiate a BTCPriceRecord with a zero price value.

## Expected Result
The model should raise BTCPriceRecordValidationError because prices must be positive and finite.

## Actual Result
PASS: Verified expected result. The model should raise BTCPriceRecordValidationError because prices must be positive and finite.

## Application Logs
```text
No application logs were emitted during this test.
```