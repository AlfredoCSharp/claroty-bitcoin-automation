# Test Report: tests/integration/test_file_handler_graph_integration.py::test_file_handler_and_graph_generator_work_together_with_real_files

- Test Type: integration
- Outcome: passed

## Actions
Run local integration scenario for `tests/integration/test_file_handler_graph_integration.py::test_file_handler_and_graph_generator_work_together_with_real_files` using real component collaboration and local files.

## Expected Result
The connected local components should interact correctly and produce the expected local artifacts or persisted data.

## Actual Result
PASS: The scenario passed and all assertions completed successfully.

## Application Logs
```text
INFO     btc_app.FileHandler:file_handler.py:76 Saved 3 BTC records to tests\_tmp\1e2723e0-57fb-4883-97fa-fa3aa3d3567a\btc_prices.json
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\1e2723e0-57fb-4883-97fa-fa3aa3d3567a\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 3 BTC records from tests\_tmp\1e2723e0-57fb-4883-97fa-fa3aa3d3567a\btc_prices.json
INFO     btc_app.GraphGenerator:graph_generator.py:129 Wrote graph metadata to tests\_tmp\1e2723e0-57fb-4883-97fa-fa3aa3d3567a\btc_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:102 Generated BTC graph with 3 points at tests\_tmp\1e2723e0-57fb-4883-97fa-fa3aa3d3567a\btc_graph.png
```