# Test Report: tests/unit/test_graph_generator.py::test_graph_rolling_average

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
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from tests\_tmp\53790630-5d45-4dd8-afc4-15955ea9122d\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from tests\_tmp\53790630-5d45-4dd8-afc4-15955ea9122d\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to tests\_tmp\53790630-5d45-4dd8-afc4-15955ea9122d\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to tests\_tmp\53790630-5d45-4dd8-afc4-15955ea9122d\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to tests\_tmp\53790630-5d45-4dd8-afc4-15955ea9122d\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to tests\_tmp\53790630-5d45-4dd8-afc4-15955ea9122d\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to tests\_tmp\53790630-5d45-4dd8-afc4-15955ea9122d\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to tests\_tmp\53790630-5d45-4dd8-afc4-15955ea9122d\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 3 evenly spaced sample point(s) at tests\_tmp\53790630-5d45-4dd8-afc4-15955ea9122d\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 3 evenly spaced sample point(s) at tests\_tmp\53790630-5d45-4dd8-afc4-15955ea9122d\bitcoin_graph.png
```