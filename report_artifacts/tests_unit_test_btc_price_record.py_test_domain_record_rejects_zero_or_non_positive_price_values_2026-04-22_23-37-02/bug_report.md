# Test Report: tests/unit/test_btc_price_record.py::test_domain_record_rejects_zero_or_non_positive_price_values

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