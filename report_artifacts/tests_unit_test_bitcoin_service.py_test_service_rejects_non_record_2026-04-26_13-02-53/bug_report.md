# Test Report: tests/unit/test_bitcoin_service.py::test_service_rejects_non_record

- Test Type: unit
- Outcome: passed

## Actions
Pass a plain dictionary into BTCService.save_record() instead of a BTCPriceRecord instance.

## Expected Result
The service should raise a TypeError that clearly states a BTCPriceRecord is required.

## Actual Result
PASS: Verified expected result. The service should raise a TypeError that clearly states a BTCPriceRecord is required.

## Application Logs
```text
No application logs were emitted during this test.
```