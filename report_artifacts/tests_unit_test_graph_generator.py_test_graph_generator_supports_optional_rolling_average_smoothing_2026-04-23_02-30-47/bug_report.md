# Test Report: tests/unit/test_graph_generator.py::test_graph_generator_supports_optional_rolling_average_smoothing

- Test Type: unit
- Outcome: passed

## Actions
Generate a graph with an explicit rolling-average window enabled.

## Expected Result
The metadata should record the configured smoothing window without affecting graph generation.

## Actual Result
PASS: Verified expected result. The metadata should record the configured smoothing window without affecting graph generation.

## Application Logs
```text
INFO     btc_app.GraphGenerator:graph_generator.py:48 Starting graph generation from tests\_tmp\01fd3a56-971c-40ff-be99-18cda32da874\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:48 Starting graph generation from tests\_tmp\01fd3a56-971c-40ff-be99-18cda32da874\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:135 Saving BTC graph to tests\_tmp\01fd3a56-971c-40ff-be99-18cda32da874\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:135 Saving BTC graph to tests\_tmp\01fd3a56-971c-40ff-be99-18cda32da874\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:174 Saving graph metadata to tests\_tmp\01fd3a56-971c-40ff-be99-18cda32da874\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:174 Saving graph metadata to tests\_tmp\01fd3a56-971c-40ff-be99-18cda32da874\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:179 Wrote graph metadata to tests\_tmp\01fd3a56-971c-40ff-be99-18cda32da874\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:179 Wrote graph metadata to tests\_tmp\01fd3a56-971c-40ff-be99-18cda32da874\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:146 Generated BTC graph with 3 points at tests\_tmp\01fd3a56-971c-40ff-be99-18cda32da874\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:146 Generated BTC graph with 3 points at tests\_tmp\01fd3a56-971c-40ff-be99-18cda32da874\bitcoin_graph.png
```