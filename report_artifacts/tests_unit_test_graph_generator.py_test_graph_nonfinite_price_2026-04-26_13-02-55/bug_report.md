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
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from tests\_tmp\5d77ccc0-0766-4b01-ab08-c0be557be2cf\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from tests\_tmp\5d77ccc0-0766-4b01-ab08-c0be557be2cf\unused.json
```