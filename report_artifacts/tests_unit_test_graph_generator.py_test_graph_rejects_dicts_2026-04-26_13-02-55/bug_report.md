# Test Report: tests/unit/test_graph_generator.py::test_graph_rejects_dicts

- Test Type: unit
- Outcome: passed

## Actions
Provide plain dictionaries to the graph generator instead of BTCPriceRecord or record-like objects.

## Expected Result
The graph generator should raise ValueError explaining that BTCPriceRecord-style objects are required.

## Actual Result
PASS: Verified expected result. The graph generator should raise ValueError explaining that BTCPriceRecord-style objects are required.

## Application Logs
```text
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from tests\_tmp\b9db630d-eac4-4411-bc67-03880838f77e\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from tests\_tmp\b9db630d-eac4-4411-bc67-03880838f77e\unused.json
```