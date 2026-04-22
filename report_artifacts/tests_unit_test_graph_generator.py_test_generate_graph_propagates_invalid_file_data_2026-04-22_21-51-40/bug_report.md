# Test Report: tests/unit/test_graph_generator.py::test_generate_graph_propagates_invalid_file_data

- Test Type: unit
- Outcome: passed

## Actions
Run isolated unit scenario for `tests/unit/test_graph_generator.py::test_generate_graph_propagates_invalid_file_data` with mocked or dummy dependencies.

## Expected Result
The unit under test should return the expected result or raise the expected exception, and all assertions should pass.

## Actual Result
PASS: The scenario passed and all assertions completed successfully.

## Application Logs
```text
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\6f0a28f7-a5a9-4bdb-98d1-3142ffd7874d\bitcoin_prices.json
ERROR    btc_app.FileHandler:file_handler.py:57 Output JSON contains invalid BTC record data: Stored record contains an invalid timestamp
```