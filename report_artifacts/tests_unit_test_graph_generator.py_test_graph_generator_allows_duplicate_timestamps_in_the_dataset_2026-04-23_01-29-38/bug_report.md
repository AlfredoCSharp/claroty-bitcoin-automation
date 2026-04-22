# Test Report: tests/unit/test_graph_generator.py::test_graph_generator_allows_duplicate_timestamps_in_the_dataset

- Test Type: unit
- Outcome: passed

## Actions
Generate a graph from records that share the same timestamp but have different prices.

## Expected Result
The graph generator should still create the graph and metadata without raising an error.

## Actual Result
PASS: Verified expected result. The graph generator should still create the graph and metadata without raising an error.

## Application Logs
```text
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\6b14b70d-3c3d-487a-8561-31f79bbd75ab\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\6b14b70d-3c3d-487a-8561-31f79bbd75ab\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:94 Saving BTC graph to tests\_tmp\6b14b70d-3c3d-487a-8561-31f79bbd75ab\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:94 Saving BTC graph to tests\_tmp\6b14b70d-3c3d-487a-8561-31f79bbd75ab\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:126 Saving graph metadata to tests\_tmp\6b14b70d-3c3d-487a-8561-31f79bbd75ab\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:126 Saving graph metadata to tests\_tmp\6b14b70d-3c3d-487a-8561-31f79bbd75ab\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:131 Wrote graph metadata to tests\_tmp\6b14b70d-3c3d-487a-8561-31f79bbd75ab\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:131 Wrote graph metadata to tests\_tmp\6b14b70d-3c3d-487a-8561-31f79bbd75ab\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:103 Generated BTC graph with 2 points at tests\_tmp\6b14b70d-3c3d-487a-8561-31f79bbd75ab\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:103 Generated BTC graph with 2 points at tests\_tmp\6b14b70d-3c3d-487a-8561-31f79bbd75ab\bitcoin_graph.png
```