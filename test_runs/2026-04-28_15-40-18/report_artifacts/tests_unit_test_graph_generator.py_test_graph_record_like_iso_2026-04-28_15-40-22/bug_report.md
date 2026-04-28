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
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_record_like_iso\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_record_like_iso\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_record_like_iso\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_record_like_iso\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_record_like_iso\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_record_like_iso\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_record_like_iso\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_record_like_iso\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 2 evenly spaced sample point(s) at test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_record_like_iso\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 2 evenly spaced sample point(s) at test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_record_like_iso\bitcoin_graph.png
```