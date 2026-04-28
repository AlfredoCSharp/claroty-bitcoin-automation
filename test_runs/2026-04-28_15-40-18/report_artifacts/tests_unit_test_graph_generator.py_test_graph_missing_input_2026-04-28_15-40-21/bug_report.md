# Test Report: tests/unit/test_graph_generator.py::test_graph_missing_input

- Test Type: unit
- Outcome: passed

## Actions
Run GraphGenerator.generate_graph() with an input path that does not exist.

## Expected Result
The graph generator should raise FileNotFoundError before attempting to render a chart.

## Actual Result
PASS: Verified expected result. The graph generator should raise FileNotFoundError before attempting to render a chart.

## Application Logs
```text
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_missing_input\missing_file.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_missing_input\missing_file.json
ERROR    btc_app.GraphGenerator:graph_generator.py:56 Input file does not exist: test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_missing_input\missing_file.json
ERROR    btc_app.GraphGenerator:graph_generator.py:56 Input file does not exist: test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_missing_input\missing_file.json
```