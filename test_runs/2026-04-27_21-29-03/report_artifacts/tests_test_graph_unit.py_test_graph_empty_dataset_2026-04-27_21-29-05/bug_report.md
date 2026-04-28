# Test Report: tests/test_graph_unit.py::test_graph_empty_dataset

- Test Type: unit
- Outcome: passed

## Actions
Run isolated unit scenario for `tests/test_graph_unit.py::test_graph_empty_dataset` with mocked or dummy dependencies.

## Expected Result
The unit under test should return the expected result or raise the expected exception, and all assertions should pass.

## Actual Result
PASS: Verified expected result. The unit under test should return the expected result or raise the expected exception, and all assertions should pass.

## Application Logs
```text
INFO     btc_app.FileHandler:file_handler.py:76 Saved 0 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_test_graph_unit.py_test_graph_empty_dataset\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 0 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_test_graph_unit.py_test_graph_empty_dataset\btc_prices.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-27_21-29-03\generated\tests_test_graph_unit.py_test_graph_empty_dataset\btc_prices.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-27_21-29-03\generated\tests_test_graph_unit.py_test_graph_empty_dataset\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 0 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_test_graph_unit.py_test_graph_empty_dataset\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 0 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_test_graph_unit.py_test_graph_empty_dataset\btc_prices.json
ERROR    btc_app.GraphGenerator:graph_generator.py:63 No records found in JSON file: test_runs\2026-04-27_21-29-03\generated\tests_test_graph_unit.py_test_graph_empty_dataset\btc_prices.json
ERROR    btc_app.GraphGenerator:graph_generator.py:63 No records found in JSON file: test_runs\2026-04-27_21-29-03\generated\tests_test_graph_unit.py_test_graph_empty_dataset\btc_prices.json
```