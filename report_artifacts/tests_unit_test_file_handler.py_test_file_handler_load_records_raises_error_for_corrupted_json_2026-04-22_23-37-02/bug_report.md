# Test Report: tests/unit/test_file_handler.py::test_file_handler_load_records_raises_error_for_corrupted_json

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
ERROR    btc_app.FileHandler:file_handler.py:44 Output file contains invalid JSON: tests\_tmp\7340b966-9a87-4bde-bde1-72bec5df44af\corrupted.json
ERROR    btc_app.FileHandler:file_handler.py:44 Output file contains invalid JSON: tests\_tmp\7340b966-9a87-4bde-bde1-72bec5df44af\corrupted.json
```