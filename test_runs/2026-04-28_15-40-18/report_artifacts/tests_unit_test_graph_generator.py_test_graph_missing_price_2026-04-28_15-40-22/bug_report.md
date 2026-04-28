# Test Report: tests/unit/test_graph_generator.py::test_graph_missing_price

- Test Type: unit
- Outcome: passed

## Actions
Generate a graph from a record-like object whose price_usd is None.

## Expected Result
The graph generator should raise ValueError indicating that price_usd is missing.

## Actual Result
PASS: Verified expected result. The graph generator should raise ValueError indicating that price_usd is missing.

## Application Logs
```text
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_missing_price\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_missing_price\unused.json
```