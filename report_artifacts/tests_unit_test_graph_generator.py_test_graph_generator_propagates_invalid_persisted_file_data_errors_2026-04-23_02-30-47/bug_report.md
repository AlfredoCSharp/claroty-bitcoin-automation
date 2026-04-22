# Test Report: tests/unit/test_graph_generator.py::test_graph_generator_propagates_invalid_persisted_file_data_errors

- Test Type: unit
- Outcome: passed

## Actions
Write invalid BTC record data to disk and call GraphGenerator.generate_graph() using the real FileHandler path.

## Expected Result
The graph generator should surface FileHandlerError instead of hiding the invalid file-data failure.

## Actual Result
PASS: Verified expected result. The graph generator should surface FileHandlerError instead of hiding the invalid file-data failure.

## Application Logs
```text
INFO     btc_app.GraphGenerator:graph_generator.py:48 Starting graph generation from tests\_tmp\c5402fc0-0ca7-4de6-bb2a-e82ef6836c0f\bitcoin_prices.json
INFO     btc_app.GraphGenerator:graph_generator.py:48 Starting graph generation from tests\_tmp\c5402fc0-0ca7-4de6-bb2a-e82ef6836c0f\bitcoin_prices.json
ERROR    btc_app.FileHandler:file_handler.py:57 Output JSON contains invalid BTC record data: Stored record contains an invalid timestamp
ERROR    btc_app.FileHandler:file_handler.py:57 Output JSON contains invalid BTC record data: Stored record contains an invalid timestamp
```