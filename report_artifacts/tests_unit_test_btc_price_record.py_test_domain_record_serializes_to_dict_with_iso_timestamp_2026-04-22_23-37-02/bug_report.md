# Test Report: tests/unit/test_btc_price_record.py::test_domain_record_serializes_to_dict_with_iso_timestamp

- Test Type: unit
- Outcome: passed

## Actions
Convert a BTCPriceRecord instance into a plain dictionary using to_dict().

## Expected Result
The serialized payload should contain an ISO 8601 timestamp string and the original numeric price.

## Actual Result
PASS: Verified expected result. The serialized payload should contain an ISO 8601 timestamp string and the original numeric price.

## Application Logs
```text
No application logs were emitted during this test.
```