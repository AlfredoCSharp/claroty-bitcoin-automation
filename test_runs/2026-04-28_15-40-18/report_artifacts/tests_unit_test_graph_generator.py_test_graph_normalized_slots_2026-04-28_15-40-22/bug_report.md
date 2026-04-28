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
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_normalized_slots\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_normalized_slots\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_normalized_slots\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_normalized_slots\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_normalized_slots\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_normalized_slots\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_normalized_slots\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_normalized_slots\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 3 evenly spaced sample point(s) at test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_normalized_slots\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 3 evenly spaced sample point(s) at test_runs\2026-04-28_15-40-18\generated\tests_unit_test_graph_generator.py_test_graph_normalized_slots\bitcoin_graph.png
```