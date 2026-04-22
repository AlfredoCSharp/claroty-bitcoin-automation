# Test Report: tests/unit/test_graph_generator.py::test_graph_generator_raises_when_a_record_is_missing_timestamp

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
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\ad0f314c-4ca5-4a14-beb4-1382bf3f2972\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\ad0f314c-4ca5-4a14-beb4-1382bf3f2972\unused.json
```