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
ERROR    btc_app.FileHandler:file_handler.py:44 Output file contains invalid JSON: tests\_tmp\dae401b7-7ee6-40b5-af49-b395879e3d39\corrupted.json
ERROR    btc_app.FileHandler:file_handler.py:44 Output file contains invalid JSON: tests\_tmp\dae401b7-7ee6-40b5-af49-b395879e3d39\corrupted.json
```