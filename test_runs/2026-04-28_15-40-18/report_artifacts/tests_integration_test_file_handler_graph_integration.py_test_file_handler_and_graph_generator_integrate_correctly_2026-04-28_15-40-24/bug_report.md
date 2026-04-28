# Test Report: tests/integration/test_file_handler_graph_integration.py::test_file_handler_and_graph_generator_integrate_correctly

- Test Type: integration
- Outcome: passed

## Actions
Run local integration scenario for `tests/integration/test_file_handler_graph_integration.py::test_file_handler_and_graph_generator_integrate_correctly` using real component collaboration and local files.

## Expected Result
The connected local components should interact correctly and produce the expected local artifacts or persisted data.

## Actual Result
PASS: Verified expected result. The connected local components should interact correctly and produce the expected local artifacts or persisted data.

## Application Logs
```text
INFO     btc_app.FileHandler:file_handler.py:76 Saved 3 BTC records to test_runs\2026-04-28_15-40-18\generated\tests_integration_test_file_handler_graph_integration.py_test_file_handler_and_graph_generator_integrate_correctly\btc_prices_integration.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 3 BTC records to test_runs\2026-04-28_15-40-18\generated\tests_integration_test_file_handler_graph_integration.py_test_file_handler_and_graph_generator_integrate_correctly\btc_prices_integration.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-28_15-40-18\generated\tests_integration_test_file_handler_graph_integration.py_test_file_handler_and_graph_generator_integrate_correctly\btc_prices_integration.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-28_15-40-18\generated\tests_integration_test_file_handler_graph_integration.py_test_file_handler_and_graph_generator_integrate_correctly\btc_prices_integration.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 3 BTC records from test_runs\2026-04-28_15-40-18\generated\tests_integration_test_file_handler_graph_integration.py_test_file_handler_and_graph_generator_integrate_correctly\btc_prices_integration.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 3 BTC records from test_runs\2026-04-28_15-40-18\generated\tests_integration_test_file_handler_graph_integration.py_test_file_handler_and_graph_generator_integrate_correctly\btc_prices_integration.json
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to test_runs\2026-04-28_15-40-18\generated\tests_integration_test_file_handler_graph_integration.py_test_file_handler_and_graph_generator_integrate_correctly\btc_graph_integration.png
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to test_runs\2026-04-28_15-40-18\generated\tests_integration_test_file_handler_graph_integration.py_test_file_handler_and_graph_generator_integrate_correctly\btc_graph_integration.png
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to test_runs\2026-04-28_15-40-18\generated\tests_integration_test_file_handler_graph_integration.py_test_file_handler_and_graph_generator_integrate_correctly\btc_graph_integration.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to test_runs\2026-04-28_15-40-18\generated\tests_integration_test_file_handler_graph_integration.py_test_file_handler_and_graph_generator_integrate_correctly\btc_graph_integration.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to test_runs\2026-04-28_15-40-18\generated\tests_integration_test_file_handler_graph_integration.py_test_file_handler_and_graph_generator_integrate_correctly\btc_graph_integration.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to test_runs\2026-04-28_15-40-18\generated\tests_integration_test_file_handler_graph_integration.py_test_file_handler_and_graph_generator_integrate_correctly\btc_graph_integration.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 3 evenly spaced sample point(s) at test_runs\2026-04-28_15-40-18\generated\tests_integration_test_file_handler_graph_integration.py_test_file_handler_and_graph_generator_integrate_correctly\btc_graph_integration.png
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 3 evenly spaced sample point(s) at test_runs\2026-04-28_15-40-18\generated\tests_integration_test_file_handler_graph_integration.py_test_file_handler_and_graph_generator_integrate_correctly\btc_graph_integration.png
```