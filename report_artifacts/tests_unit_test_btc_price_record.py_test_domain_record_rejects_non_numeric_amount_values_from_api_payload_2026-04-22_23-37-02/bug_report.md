# Test Report: tests/unit/test_btc_price_record.py::test_domain_record_rejects_non_numeric_amount_values_from_api_payload

- Test Type: unit
- Outcome: passed

## Actions
Call BTCPriceRecord.from_api_payload() with an amount value that cannot be converted to a float.

## Expected Result
The model should raise BTCPriceRecordValidationError describing the invalid BTC price amount.

## Actual Result
PASS: Verified expected result. The model should raise BTCPriceRecordValidationError describing the invalid BTC price amount.

## Application Logs
```text
No application logs were emitted during this test.
```