# Test Report: tests/unit/test_graph_generator.py::test_graph_generator_rejects_raw_dictionaries_as_input_records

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
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\c2d78b26-1c5a-4601-9a99-2e13848589bc\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\c2d78b26-1c5a-4601-9a99-2e13848589bc\unused.json
```