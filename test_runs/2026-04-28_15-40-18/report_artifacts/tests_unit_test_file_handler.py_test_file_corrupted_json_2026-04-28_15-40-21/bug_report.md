# Test Report: tests/unit/test_file_handler.py::test_file_corrupted_json

- Test Type: unit
- Outcome: passed

## Actions
Write malformed JSON into the output file and then call FileHandler.load_records().

## Expected Result
The file handler should raise FileHandlerError and log that the output file contains invalid JSON.

## Actual Result
PASS: Verified expected result. The file handler should raise FileHandlerError and log that the output file contains invalid JSON.

## Application Logs
```text
ERROR    btc_app.FileHandler:file_handler.py:44 Output file contains invalid JSON: test_runs\2026-04-28_15-40-18\generated\tests_unit_test_file_handler.py_test_file_corrupted_json\corrupted.json
ERROR    btc_app.FileHandler:file_handler.py:44 Output file contains invalid JSON: test_runs\2026-04-28_15-40-18\generated\tests_unit_test_file_handler.py_test_file_corrupted_json\corrupted.json
```