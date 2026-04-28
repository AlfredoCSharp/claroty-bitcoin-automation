# Test Report: tests/unit/test_graph_generator.py::test_graph_normalized_slots

- Test Type: unit
- Outcome: passed

## Actions
Generate a graph from records that share a scheduled second and leave a later second empty.

## Expected Result
The graph metadata should reflect equal sample-position plotting, keep the original sample count, and preserve source min and latest record details without bucket normalization.

## Actual Result
PASS: Verified expected result. The graph metadata should reflect equal sample-position plotting, keep the original sample count, and preserve source min and latest record details without bucket normalization.

## Application Logs
```text
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from tests\_tmp\5ab25110-91a5-4cc8-b423-8834477086d6\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from tests\_tmp\5ab25110-91a5-4cc8-b423-8834477086d6\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to tests\_tmp\5ab25110-91a5-4cc8-b423-8834477086d6\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to tests\_tmp\5ab25110-91a5-4cc8-b423-8834477086d6\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to tests\_tmp\5ab25110-91a5-4cc8-b423-8834477086d6\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to tests\_tmp\5ab25110-91a5-4cc8-b423-8834477086d6\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to tests\_tmp\5ab25110-91a5-4cc8-b423-8834477086d6\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to tests\_tmp\5ab25110-91a5-4cc8-b423-8834477086d6\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 3 evenly spaced sample point(s) at tests\_tmp\5ab25110-91a5-4cc8-b423-8834477086d6\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 3 evenly spaced sample point(s) at tests\_tmp\5ab25110-91a5-4cc8-b423-8834477086d6\bitcoin_graph.png
```