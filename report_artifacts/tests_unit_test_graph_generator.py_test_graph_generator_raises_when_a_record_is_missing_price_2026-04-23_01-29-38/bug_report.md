# Test Report: tests/unit/test_graph_generator.py::test_graph_generator_raises_when_a_record_is_missing_price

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
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\92cee60c-6ffc-42af-8f1a-093537e746f3\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\92cee60c-6ffc-42af-8f1a-093537e746f3\unused.json
```