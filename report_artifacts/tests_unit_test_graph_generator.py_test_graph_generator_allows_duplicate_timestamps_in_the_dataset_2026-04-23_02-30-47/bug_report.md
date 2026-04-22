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
INFO     btc_app.GraphGenerator:graph_generator.py:48 Starting graph generation from tests\_tmp\37bf09ce-d214-4b97-addf-008c129ec572\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:48 Starting graph generation from tests\_tmp\37bf09ce-d214-4b97-addf-008c129ec572\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:135 Saving BTC graph to tests\_tmp\37bf09ce-d214-4b97-addf-008c129ec572\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:135 Saving BTC graph to tests\_tmp\37bf09ce-d214-4b97-addf-008c129ec572\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:174 Saving graph metadata to tests\_tmp\37bf09ce-d214-4b97-addf-008c129ec572\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:174 Saving graph metadata to tests\_tmp\37bf09ce-d214-4b97-addf-008c129ec572\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:179 Wrote graph metadata to tests\_tmp\37bf09ce-d214-4b97-addf-008c129ec572\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:179 Wrote graph metadata to tests\_tmp\37bf09ce-d214-4b97-addf-008c129ec572\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:146 Generated BTC graph with 1 points at tests\_tmp\37bf09ce-d214-4b97-addf-008c129ec572\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:146 Generated BTC graph with 1 points at tests\_tmp\37bf09ce-d214-4b97-addf-008c129ec572\bitcoin_graph.png
```