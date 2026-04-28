# Test Report: tests/unit/test_graph_generator.py::test_graph_metadata_min_max_latest_match_source_data

- Test Type: unit
- Outcome: passed

## Actions
Generate a graph from a known dataset and inspect the written metadata JSON.

## Expected Result
The metadata should report min, max, and latest records using the exact source timestamps and prices selected by the current graph implementation.

## Actual Result
PASS: Verified expected result. The metadata should report min, max, and latest records using the exact source timestamps and prices selected by the current graph implementation.

## Application Logs
```text
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_metadata_min_max_latest_match_source_data\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_metadata_min_max_latest_match_source_data\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_metadata_min_max_latest_match_source_data\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_metadata_min_max_latest_match_source_data\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_metadata_min_max_latest_match_source_data\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_metadata_min_max_latest_match_source_data\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_metadata_min_max_latest_match_source_data\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_metadata_min_max_latest_match_source_data\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 3 evenly spaced sample point(s) at test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_metadata_min_max_latest_match_source_data\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 3 evenly spaced sample point(s) at test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_metadata_min_max_latest_match_source_data\bitcoin_graph.png
```