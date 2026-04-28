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
INFO     btc_app.FileHandler:file_handler.py:76 Saved 3 BTC records to tests\_tmp\2bf4ad7e-587d-4233-b557-405ce970d623\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 3 BTC records to tests\_tmp\2bf4ad7e-587d-4233-b557-405ce970d623\btc_prices.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from tests\_tmp\2bf4ad7e-587d-4233-b557-405ce970d623\btc_prices.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from tests\_tmp\2bf4ad7e-587d-4233-b557-405ce970d623\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 3 BTC records from tests\_tmp\2bf4ad7e-587d-4233-b557-405ce970d623\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 3 BTC records from tests\_tmp\2bf4ad7e-587d-4233-b557-405ce970d623\btc_prices.json
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to tests\_tmp\2bf4ad7e-587d-4233-b557-405ce970d623\btc_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to tests\_tmp\2bf4ad7e-587d-4233-b557-405ce970d623\btc_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to tests\_tmp\2bf4ad7e-587d-4233-b557-405ce970d623\btc_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to tests\_tmp\2bf4ad7e-587d-4233-b557-405ce970d623\btc_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to tests\_tmp\2bf4ad7e-587d-4233-b557-405ce970d623\btc_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to tests\_tmp\2bf4ad7e-587d-4233-b557-405ce970d623\btc_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 3 evenly spaced sample point(s) at tests\_tmp\2bf4ad7e-587d-4233-b557-405ce970d623\btc_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 3 evenly spaced sample point(s) at tests\_tmp\2bf4ad7e-587d-4233-b557-405ce970d623\btc_graph.png
```