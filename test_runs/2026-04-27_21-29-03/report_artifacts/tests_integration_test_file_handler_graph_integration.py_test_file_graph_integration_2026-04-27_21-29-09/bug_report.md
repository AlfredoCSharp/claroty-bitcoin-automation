# Test Report: tests/integration/test_file_handler_graph_integration.py::test_file_graph_integration

- Test Type: integration
- Outcome: passed

## Actions
Persist unsorted BTC domain records to a real JSON file and then generate a graph from that same file using the real graph generator.

## Expected Result
The integration should create a non-empty graph PNG, create graph metadata, and return the configured output path.

## Actual Result
PASS: Verified expected result. The integration should create a non-empty graph PNG, create graph metadata, and return the configured output path.

## Application Logs
```text
INFO     btc_app.FileHandler:file_handler.py:76 Saved 3 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_file_handler_graph_integration.py_test_file_graph_integration\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 3 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_file_handler_graph_integration.py_test_file_graph_integration\btc_prices.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_file_handler_graph_integration.py_test_file_graph_integration\btc_prices.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_file_handler_graph_integration.py_test_file_graph_integration\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 3 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_file_handler_graph_integration.py_test_file_graph_integration\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 3 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_file_handler_graph_integration.py_test_file_graph_integration\btc_prices.json
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_file_handler_graph_integration.py_test_file_graph_integration\btc_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_file_handler_graph_integration.py_test_file_graph_integration\btc_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_file_handler_graph_integration.py_test_file_graph_integration\btc_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_file_handler_graph_integration.py_test_file_graph_integration\btc_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_file_handler_graph_integration.py_test_file_graph_integration\btc_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_file_handler_graph_integration.py_test_file_graph_integration\btc_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 3 evenly spaced sample point(s) at test_runs\2026-04-27_21-29-03\generated\tests_integration_test_file_handler_graph_integration.py_test_file_graph_integration\btc_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 3 evenly spaced sample point(s) at test_runs\2026-04-27_21-29-03\generated\tests_integration_test_file_handler_graph_integration.py_test_file_graph_integration\btc_graph.png
```