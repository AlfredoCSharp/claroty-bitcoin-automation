# Test Report: tests/unit/test_graph_generator.py::test_graph_bad_persisted_data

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
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_bad_persisted_data\bitcoin_prices.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_bad_persisted_data\bitcoin_prices.json
ERROR    btc_app.FileHandler:file_handler.py:57 Output JSON contains invalid BTC record data: Stored record contains an invalid timestamp
ERROR    btc_app.FileHandler:file_handler.py:57 Output JSON contains invalid BTC record data: Stored record contains an invalid timestamp
```