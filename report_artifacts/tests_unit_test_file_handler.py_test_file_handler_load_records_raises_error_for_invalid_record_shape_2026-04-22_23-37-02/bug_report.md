# Test Report: tests/unit/test_file_handler.py::test_file_handler_load_records_raises_error_for_invalid_record_shape

- Test Type: unit
- Outcome: passed

## Actions
Write JSON containing an invalid BTC record shape and then call FileHandler.load_records().

## Expected Result
The file handler should raise FileHandlerError and log that the stored BTC record data is invalid.

## Actual Result
PASS: Verified expected result. The file handler should raise FileHandlerError and log that the stored BTC record data is invalid.

## Application Logs
```text
ERROR    btc_app.FileHandler:file_handler.py:57 Output JSON contains invalid BTC record data: Stored record contains an invalid timestamp
ERROR    btc_app.FileHandler:file_handler.py:57 Output JSON contains invalid BTC record data: Stored record contains an invalid timestamp
```