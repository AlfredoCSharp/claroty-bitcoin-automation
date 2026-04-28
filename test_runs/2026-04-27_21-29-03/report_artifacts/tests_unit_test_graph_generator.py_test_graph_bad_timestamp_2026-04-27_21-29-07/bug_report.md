# Test Report: tests/unit/test_graph_generator.py::test_graph_bad_timestamp

- Test Type: unit
- Outcome: passed

## Actions
Provide a record-like object whose timestamp is not a valid ISO 8601 string.

## Expected Result
The graph generator should raise ValueError indicating that the timestamp is invalid.

## Actual Result
PASS: Verified expected result. The graph generator should raise ValueError indicating that the timestamp is invalid.

## Application Logs
```text
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_bad_timestamp\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_bad_timestamp\unused.json
```