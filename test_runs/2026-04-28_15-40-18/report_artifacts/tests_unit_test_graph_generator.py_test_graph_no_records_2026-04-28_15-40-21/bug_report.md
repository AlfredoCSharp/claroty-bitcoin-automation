# Test Report: tests/unit/test_graph_generator.py::test_graph_no_records

- Test Type: unit
- Outcome: passed

## Actions
Create an empty BTC JSON file and then generate a graph from it.

## Expected Result
The graph generator should raise ValueError indicating that no records were found.

## Actual Result
PASS: Verified expected result. The graph generator should raise ValueError indicating that no records were found.

## Application Logs
```text
INFO     btc_app.FileHandler:file_handler.py:76 Saved 0 BTC records to test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_no_records\bitcoin_prices.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 0 BTC records to test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_no_records\bitcoin_prices.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_no_records\bitcoin_prices.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_no_records\bitcoin_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 0 BTC records from test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_no_records\bitcoin_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 0 BTC records from test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_no_records\bitcoin_prices.json
ERROR    btc_app.GraphGenerator:graph_generator.py:63 No records found in JSON file: test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_no_records\bitcoin_prices.json
ERROR    btc_app.GraphGenerator:graph_generator.py:63 No records found in JSON file: test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_no_records\bitcoin_prices.json
```