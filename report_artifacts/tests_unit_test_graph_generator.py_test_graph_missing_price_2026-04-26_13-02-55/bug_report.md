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
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from tests\_tmp\e9c030eb-1dbc-4e63-b363-916df687546d\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from tests\_tmp\e9c030eb-1dbc-4e63-b363-916df687546d\unused.json
```