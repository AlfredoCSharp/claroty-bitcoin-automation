# Test Report: tests/unit/test_file_handler.py::test_file_handler_load_records_returns_empty_list_for_missing_file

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
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: tests\_tmp\7d0b4429-9ec8-4182-8bda-392a6e9a0bdb\test_btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: tests\_tmp\7d0b4429-9ec8-4182-8bda-392a6e9a0bdb\test_btc_prices.json
```