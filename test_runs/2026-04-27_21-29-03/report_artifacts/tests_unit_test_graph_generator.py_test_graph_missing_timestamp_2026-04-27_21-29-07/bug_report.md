# Test Report: tests/unit/test_graph_generator.py::test_graph_missing_timestamp

- Test Type: unit
- Outcome: passed

## Actions
Generate a graph from a record-like object whose timestamp is None.

## Expected Result
The graph generator should raise ValueError indicating that the timestamp is missing.

## Actual Result
PASS: Verified expected result. The graph generator should raise ValueError indicating that the timestamp is missing.

## Application Logs
```text
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_missing_timestamp\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_missing_timestamp\unused.json
```