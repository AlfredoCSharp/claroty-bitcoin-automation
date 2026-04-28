# Test Report: tests/unit/test_graph_generator.py::test_graph_record_like_iso

- Test Type: unit
- Outcome: passed

## Actions
Provide record-like objects whose timestamps are ISO strings and generate the graph.

## Expected Result
The graph generator should parse the timestamps successfully and produce the graph output file.

## Actual Result
PASS: Verified expected result. The graph generator should parse the timestamps successfully and produce the graph output file.

## Application Logs
```text
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from tests\_tmp\c8e87a4a-9cb3-49e8-9aa6-963e0f26d9ac\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from tests\_tmp\c8e87a4a-9cb3-49e8-9aa6-963e0f26d9ac\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to tests\_tmp\c8e87a4a-9cb3-49e8-9aa6-963e0f26d9ac\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to tests\_tmp\c8e87a4a-9cb3-49e8-9aa6-963e0f26d9ac\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to tests\_tmp\c8e87a4a-9cb3-49e8-9aa6-963e0f26d9ac\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to tests\_tmp\c8e87a4a-9cb3-49e8-9aa6-963e0f26d9ac\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to tests\_tmp\c8e87a4a-9cb3-49e8-9aa6-963e0f26d9ac\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to tests\_tmp\c8e87a4a-9cb3-49e8-9aa6-963e0f26d9ac\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 2 evenly spaced sample point(s) at tests\_tmp\c8e87a4a-9cb3-49e8-9aa6-963e0f26d9ac\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 2 evenly spaced sample point(s) at tests\_tmp\c8e87a4a-9cb3-49e8-9aa6-963e0f26d9ac\bitcoin_graph.png
```