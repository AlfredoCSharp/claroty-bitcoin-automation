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
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\c4445398-f2ce-4379-a930-e476b99ed3b1\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\c4445398-f2ce-4379-a930-e476b99ed3b1\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:129 Wrote graph metadata to tests\_tmp\c4445398-f2ce-4379-a930-e476b99ed3b1\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:129 Wrote graph metadata to tests\_tmp\c4445398-f2ce-4379-a930-e476b99ed3b1\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:102 Generated BTC graph with 2 points at tests\_tmp\c4445398-f2ce-4379-a930-e476b99ed3b1\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:102 Generated BTC graph with 2 points at tests\_tmp\c4445398-f2ce-4379-a930-e476b99ed3b1\bitcoin_graph.png
```