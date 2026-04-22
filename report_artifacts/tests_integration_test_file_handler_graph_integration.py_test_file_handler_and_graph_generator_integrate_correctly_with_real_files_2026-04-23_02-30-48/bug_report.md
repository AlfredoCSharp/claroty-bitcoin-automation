# Test Report: tests/integration/test_file_handler_graph_integration.py::test_file_handler_and_graph_generator_integrate_correctly_with_real_files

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
INFO     btc_app.FileHandler:file_handler.py:76 Saved 3 BTC records to tests\_tmp\eab3f5cc-6408-4e41-ac11-d0dea7459f5c\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 3 BTC records to tests\_tmp\eab3f5cc-6408-4e41-ac11-d0dea7459f5c\btc_prices.json
INFO     btc_app.GraphGenerator:graph_generator.py:48 Starting graph generation from tests\_tmp\eab3f5cc-6408-4e41-ac11-d0dea7459f5c\btc_prices.json
INFO     btc_app.GraphGenerator:graph_generator.py:48 Starting graph generation from tests\_tmp\eab3f5cc-6408-4e41-ac11-d0dea7459f5c\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 3 BTC records from tests\_tmp\eab3f5cc-6408-4e41-ac11-d0dea7459f5c\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 3 BTC records from tests\_tmp\eab3f5cc-6408-4e41-ac11-d0dea7459f5c\btc_prices.json
INFO     btc_app.GraphGenerator:graph_generator.py:135 Saving BTC graph to tests\_tmp\eab3f5cc-6408-4e41-ac11-d0dea7459f5c\btc_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:135 Saving BTC graph to tests\_tmp\eab3f5cc-6408-4e41-ac11-d0dea7459f5c\btc_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:174 Saving graph metadata to tests\_tmp\eab3f5cc-6408-4e41-ac11-d0dea7459f5c\btc_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:174 Saving graph metadata to tests\_tmp\eab3f5cc-6408-4e41-ac11-d0dea7459f5c\btc_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:179 Wrote graph metadata to tests\_tmp\eab3f5cc-6408-4e41-ac11-d0dea7459f5c\btc_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:179 Wrote graph metadata to tests\_tmp\eab3f5cc-6408-4e41-ac11-d0dea7459f5c\btc_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:146 Generated BTC graph with 3 points at tests\_tmp\eab3f5cc-6408-4e41-ac11-d0dea7459f5c\btc_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:146 Generated BTC graph with 3 points at tests\_tmp\eab3f5cc-6408-4e41-ac11-d0dea7459f5c\btc_graph.png
```