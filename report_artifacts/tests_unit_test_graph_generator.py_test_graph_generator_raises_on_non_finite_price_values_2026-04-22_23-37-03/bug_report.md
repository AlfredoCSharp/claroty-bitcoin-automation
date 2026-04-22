# Test Report: tests/unit/test_graph_generator.py::test_graph_generator_raises_on_non_finite_price_values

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
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\da1957ab-d787-49b8-aef8-75793847e555\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\da1957ab-d787-49b8-aef8-75793847e555\unused.json
```