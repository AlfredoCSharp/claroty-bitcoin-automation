# Test Report: tests/unit/test_graph_generator.py::test_graph_generator_accepts_record_like_objects_with_iso_timestamp_strings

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
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\1e7b682d-3a5b-4199-b2b4-b38d7b864228\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\1e7b682d-3a5b-4199-b2b4-b38d7b864228\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:129 Wrote graph metadata to tests\_tmp\1e7b682d-3a5b-4199-b2b4-b38d7b864228\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:129 Wrote graph metadata to tests\_tmp\1e7b682d-3a5b-4199-b2b4-b38d7b864228\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:102 Generated BTC graph with 2 points at tests\_tmp\1e7b682d-3a5b-4199-b2b4-b38d7b864228\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:102 Generated BTC graph with 2 points at tests\_tmp\1e7b682d-3a5b-4199-b2b4-b38d7b864228\bitcoin_graph.png
```