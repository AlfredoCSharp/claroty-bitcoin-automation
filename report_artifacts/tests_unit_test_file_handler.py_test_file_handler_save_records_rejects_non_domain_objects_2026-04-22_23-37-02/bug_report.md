# Test Report: tests/unit/test_file_handler.py::test_file_handler_save_records_rejects_non_domain_objects

- Test Type: unit
- Outcome: passed

## Actions
Attempt to save a plain dictionary instead of BTCPriceRecord objects.

## Expected Result
The file handler should raise TypeError indicating that BTCPriceRecord instances are required.

## Actual Result
PASS: Verified expected result. The file handler should raise TypeError indicating that BTCPriceRecord instances are required.

## Application Logs
```text
No application logs were emitted during this test.
```