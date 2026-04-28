# Test Report: tests/unit/test_graph_generator.py::test_graph_unsorted_records

- Test Type: unit
- Outcome: passed

## Actions
Provide unsorted BTCPriceRecord objects through the file handler and generate the graph artifact.

## Expected Result
The graph generator should sort the data, create the PNG file, create metadata, and return the output path.

## Actual Result
PASS: Verified expected result. The graph generator should sort the data, create the PNG file, create metadata, and return the output path.

## Application Logs
```text
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_unsorted_records\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_unsorted_records\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_unsorted_records\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_unsorted_records\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_unsorted_records\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_unsorted_records\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_unsorted_records\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_unsorted_records\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 3 evenly spaced sample point(s) at test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_unsorted_records\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 3 evenly spaced sample point(s) at test_runs\2026-04-27_21-29-03\generated\tests_unit_test_graph_generator.py_test_graph_unsorted_records\bitcoin_graph.png
```