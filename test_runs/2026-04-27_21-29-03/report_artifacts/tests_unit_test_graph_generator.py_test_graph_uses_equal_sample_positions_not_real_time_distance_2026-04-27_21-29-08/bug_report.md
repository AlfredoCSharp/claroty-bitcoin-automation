# Test Report: tests/unit/test_graph_generator.py::test_graph_uses_equal_sample_positions_not_real_time_distance

- Test Type: unit
- Outcome: passed

## Actions
Generate a graph from records separated by uneven real-world time gaps and inspect the metadata JSON.

## Expected Result
The metadata should explicitly report equal sample-position plotting so the graph does not visually space points by elapsed real time.

## Actual Result
PASS: Verified expected result. The metadata should explicitly report equal sample-position plotting so the graph does not visually space points by elapsed real time.

## Application Logs
```text
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_uses_equal_sample_positions_not_real_time_distance\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_uses_equal_sample_positions_not_real_time_distance\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_uses_equal_sample_positions_not_real_time_distance\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_uses_equal_sample_positions_not_real_time_distance\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_uses_equal_sample_positions_not_real_time_distance\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_uses_equal_sample_positions_not_real_time_distance\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_uses_equal_sample_positions_not_real_time_distance\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_uses_equal_sample_positions_not_real_time_distance\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 3 evenly spaced sample point(s) at test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_uses_equal_sample_positions_not_real_time_distance\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 3 evenly spaced sample point(s) at test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_uses_equal_sample_positions_not_real_time_distance\bitcoin_graph.png
```