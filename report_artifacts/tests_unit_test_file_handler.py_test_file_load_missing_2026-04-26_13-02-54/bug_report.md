# Test Report: tests/unit/test_file_handler.py::test_file_load_missing

- Test Type: unit
- Outcome: passed

## Actions
Load BTC records from a path that has not been created.

## Expected Result
The file handler should return an empty list instead of failing.

## Actual Result
PASS: Verified expected result. The file handler should return an empty list instead of failing.

## Application Logs
```text
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: tests\_tmp\eb07f0ce-42f6-42eb-8c88-a4c9882544cb\test_btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: tests\_tmp\eb07f0ce-42f6-42eb-8c88-a4c9882544cb\test_btc_prices.json
```