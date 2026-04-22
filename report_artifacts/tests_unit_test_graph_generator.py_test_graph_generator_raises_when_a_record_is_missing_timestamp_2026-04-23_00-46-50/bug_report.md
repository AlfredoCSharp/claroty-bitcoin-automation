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
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\b1ca9cf0-27bb-4142-a070-9527b2bd9a7a\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\b1ca9cf0-27bb-4142-a070-9527b2bd9a7a\unused.json
```