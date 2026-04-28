# Test Report: tests/unit/test_graph_generator.py::test_graph_nonfinite_price

- Test Type: unit
- Outcome: passed

## Actions
Provide a record-like object whose price is infinite and attempt to render the graph.

## Expected Result
The graph generator should raise ValueError because graph input prices must be finite numeric values.

## Actual Result
PASS: Verified expected result. The graph generator should raise ValueError because graph input prices must be finite numeric values.

## Application Logs
```text
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_nonfinite_price\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_nonfinite_price\unused.json
```