# Test Report: tests/unit/test_graph_generator.py::test_graph_generator_buckets_by_scheduled_second_and_preserves_missing_seconds

- Test Type: unit
- Outcome: passed

## Actions
Generate a graph from records that share a scheduled second and leave a later second empty.

## Expected Result
The graph metadata should report one-second bucket aggregation, preserve the missing second in the time range, and use averaged bucket prices.

## Actual Result
PASS: Verified expected result. The graph metadata should report one-second bucket aggregation, preserve the missing second in the time range, and use averaged bucket prices.

## Application Logs
```text
INFO     btc_app.GraphGenerator:graph_generator.py:48 Starting graph generation from tests\_tmp\81e0e08a-891e-431c-b935-4e468777c4aa\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:48 Starting graph generation from tests\_tmp\81e0e08a-891e-431c-b935-4e468777c4aa\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:135 Saving BTC graph to tests\_tmp\81e0e08a-891e-431c-b935-4e468777c4aa\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:135 Saving BTC graph to tests\_tmp\81e0e08a-891e-431c-b935-4e468777c4aa\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:174 Saving graph metadata to tests\_tmp\81e0e08a-891e-431c-b935-4e468777c4aa\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:174 Saving graph metadata to tests\_tmp\81e0e08a-891e-431c-b935-4e468777c4aa\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:179 Wrote graph metadata to tests\_tmp\81e0e08a-891e-431c-b935-4e468777c4aa\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:179 Wrote graph metadata to tests\_tmp\81e0e08a-891e-431c-b935-4e468777c4aa\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:146 Generated BTC graph with 2 points at tests\_tmp\81e0e08a-891e-431c-b935-4e468777c4aa\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:146 Generated BTC graph with 2 points at tests\_tmp\81e0e08a-891e-431c-b935-4e468777c4aa\bitcoin_graph.png
```