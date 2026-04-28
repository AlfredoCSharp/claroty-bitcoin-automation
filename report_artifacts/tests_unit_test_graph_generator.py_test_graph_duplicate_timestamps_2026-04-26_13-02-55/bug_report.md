# Test Report: tests/unit/test_graph_generator.py::test_graph_duplicate_timestamps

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
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from tests\_tmp\6a99c610-fe7e-496e-b470-4ce0833bf12c\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from tests\_tmp\6a99c610-fe7e-496e-b470-4ce0833bf12c\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to tests\_tmp\6a99c610-fe7e-496e-b470-4ce0833bf12c\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to tests\_tmp\6a99c610-fe7e-496e-b470-4ce0833bf12c\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to tests\_tmp\6a99c610-fe7e-496e-b470-4ce0833bf12c\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to tests\_tmp\6a99c610-fe7e-496e-b470-4ce0833bf12c\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to tests\_tmp\6a99c610-fe7e-496e-b470-4ce0833bf12c\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to tests\_tmp\6a99c610-fe7e-496e-b470-4ce0833bf12c\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 2 evenly spaced sample point(s) at tests\_tmp\6a99c610-fe7e-496e-b470-4ce0833bf12c\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 2 evenly spaced sample point(s) at tests\_tmp\6a99c610-fe7e-496e-b470-4ce0833bf12c\bitcoin_graph.png
```