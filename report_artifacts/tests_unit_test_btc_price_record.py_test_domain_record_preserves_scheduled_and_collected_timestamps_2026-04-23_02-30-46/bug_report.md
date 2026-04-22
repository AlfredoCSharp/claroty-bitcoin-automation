# Test Report: tests/unit/test_btc_price_record.py::test_domain_record_preserves_scheduled_and_collected_timestamps

- Test Type: unit
- Outcome: passed

## Actions
Instantiate a BTCPriceRecord with different scheduled_at and collected_at values.

## Expected Result
The record should preserve both timestamps while keeping timestamp as a backward-compatible alias to scheduled_at.

## Actual Result
PASS: Verified expected result. The record should preserve both timestamps while keeping timestamp as a backward-compatible alias to scheduled_at.

## Application Logs
```text
No application logs were emitted during this test.
```