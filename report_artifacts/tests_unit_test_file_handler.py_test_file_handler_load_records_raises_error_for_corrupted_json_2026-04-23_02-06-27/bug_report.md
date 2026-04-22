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
ERROR    btc_app.FileHandler:file_handler.py:44 Output file contains invalid JSON: tests\_tmp\29236044-4027-48da-875f-1b61e956751b\corrupted.json
ERROR    btc_app.FileHandler:file_handler.py:44 Output file contains invalid JSON: tests\_tmp\29236044-4027-48da-875f-1b61e956751b\corrupted.json
```