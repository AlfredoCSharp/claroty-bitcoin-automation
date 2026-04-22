# Test Report: tests/unit/test_btc_price_record.py::test_domain_record_builds_from_api_payload_with_valid_amount

- Test Type: unit
- Outcome: passed

## Actions
Create a BTCPriceRecord from a Coinbase-style payload containing a valid amount and a fixed timestamp.

## Expected Result
The resulting domain object should preserve the timestamp and convert the amount into a float price in USD.

## Actual Result
PASS: Verified expected result. The resulting domain object should preserve the timestamp and convert the amount into a float price in USD.

## Application Logs
```text
No application logs were emitted during this test.
```