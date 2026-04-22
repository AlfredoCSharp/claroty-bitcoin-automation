# Test Report: tests/unit/test_graph_generator.py::test_graph_generator_raises_on_invalid_iso_timestamp_strings

- Test Type: unit
- Outcome: passed

## Actions
Provide a record-like object whose timestamp is not a valid ISO 8601 string.

## Expected Result
The graph generator should raise ValueError indicating that the timestamp is invalid.

## Actual Result
PASS: Verified expected result. The graph generator should raise ValueError indicating that the timestamp is invalid.

## Application Logs
```text
INFO     btc_app.GraphGenerator:graph_generator.py:48 Starting graph generation from tests\_tmp\5fb43b2b-2e49-456d-afce-ab5287bb46f0\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:48 Starting graph generation from tests\_tmp\5fb43b2b-2e49-456d-afce-ab5287bb46f0\unused.json
```