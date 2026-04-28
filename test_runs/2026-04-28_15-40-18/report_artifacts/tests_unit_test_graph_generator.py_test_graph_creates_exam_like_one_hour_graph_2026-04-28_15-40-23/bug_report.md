# Test Report: tests/unit/test_graph_generator.py::test_graph_creates_exam_like_one_hour_graph

- Test Type: unit
- Outcome: passed

## Actions
Generate a graph from sixty one-minute BTC samples representing a one-hour collection window.

## Expected Result
The graph generator should create the PNG and metadata successfully for a realistic one-hour assignment-style dataset.

## Actual Result
PASS: Verified expected result. The graph generator should create the PNG and metadata successfully for a realistic one-hour assignment-style dataset.

## Application Logs
```text
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_creates_exam_like_one_hour_graph\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_creates_exam_like_one_hour_graph\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_creates_exam_like_one_hour_graph\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_creates_exam_like_one_hour_graph\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_creates_exam_like_one_hour_graph\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_creates_exam_like_one_hour_graph\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_creates_exam_like_one_hour_graph\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_creates_exam_like_one_hour_graph\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 60 evenly spaced sample point(s) at test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_creates_exam_like_one_hour_graph\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 60 evenly spaced sample point(s) at test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_creates_exam_like_one_hour_graph\bitcoin_graph.png
```