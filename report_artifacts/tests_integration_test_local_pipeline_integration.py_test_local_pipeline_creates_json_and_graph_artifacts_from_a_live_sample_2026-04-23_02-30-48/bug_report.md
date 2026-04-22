# Test Report: tests/integration/test_local_pipeline_integration.py::test_local_pipeline_creates_json_and_graph_artifacts_from_a_live_sample

- Test Type: integration
- Outcome: passed

## Actions
Collect one live BTC record, save it through the real FileHandler, and generate a graph through the real GraphGenerator without sending email.

## Expected Result
The integration should create the JSON file, create the graph PNG, return the graph path, and allow the maximum stored price to be queried successfully.

## Actual Result
PASS: Verified expected result. The integration should create the JSON file, create the graph PNG, return the graph path, and allow the maximum stored price to be queried successfully.

## Application Logs
```text
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.571 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.571 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-22T10:00:00+00:00', 'scheduled_at': '2026-04-22T10:00:00+00:00', 'collected_at': '2026-04-22T10:00:00+00:00', 'price_usd': 78332.645}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-22T10:00:00+00:00', 'scheduled_at': '2026-04-22T10:00:00+00:00', 'collected_at': '2026-04-22T10:00:00+00:00', 'price_usd': 78332.645}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\ba1ccd8d-3597-4c81-b88b-d2938556f205\btc_prices.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\ba1ccd8d-3597-4c81-b88b-d2938556f205\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: tests\_tmp\ba1ccd8d-3597-4c81-b88b-d2938556f205\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: tests\_tmp\ba1ccd8d-3597-4c81-b88b-d2938556f205\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 1 BTC records to tests\_tmp\ba1ccd8d-3597-4c81-b88b-d2938556f205\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 1 BTC records to tests\_tmp\ba1ccd8d-3597-4c81-b88b-d2938556f205\btc_prices.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\ba1ccd8d-3597-4c81-b88b-d2938556f205\btc_prices.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\ba1ccd8d-3597-4c81-b88b-d2938556f205\btc_prices.json
INFO     btc_app.GraphGenerator:graph_generator.py:48 Starting graph generation from tests\_tmp\ba1ccd8d-3597-4c81-b88b-d2938556f205\btc_prices.json
INFO     btc_app.GraphGenerator:graph_generator.py:48 Starting graph generation from tests\_tmp\ba1ccd8d-3597-4c81-b88b-d2938556f205\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from tests\_tmp\ba1ccd8d-3597-4c81-b88b-d2938556f205\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from tests\_tmp\ba1ccd8d-3597-4c81-b88b-d2938556f205\btc_prices.json
INFO     btc_app.GraphGenerator:graph_generator.py:135 Saving BTC graph to tests\_tmp\ba1ccd8d-3597-4c81-b88b-d2938556f205\btc_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:135 Saving BTC graph to tests\_tmp\ba1ccd8d-3597-4c81-b88b-d2938556f205\btc_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:174 Saving graph metadata to tests\_tmp\ba1ccd8d-3597-4c81-b88b-d2938556f205\btc_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:174 Saving graph metadata to tests\_tmp\ba1ccd8d-3597-4c81-b88b-d2938556f205\btc_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:179 Wrote graph metadata to tests\_tmp\ba1ccd8d-3597-4c81-b88b-d2938556f205\btc_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:179 Wrote graph metadata to tests\_tmp\ba1ccd8d-3597-4c81-b88b-d2938556f205\btc_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:146 Generated BTC graph with 1 points at tests\_tmp\ba1ccd8d-3597-4c81-b88b-d2938556f205\btc_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:146 Generated BTC graph with 1 points at tests\_tmp\ba1ccd8d-3597-4c81-b88b-d2938556f205\btc_graph.png
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from tests\_tmp\ba1ccd8d-3597-4c81-b88b-d2938556f205\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from tests\_tmp\ba1ccd8d-3597-4c81-b88b-d2938556f205\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:103 Calculated max BTC price 78332.65 from 1 records
INFO     btc_app.FileHandler:file_handler.py:103 Calculated max BTC price 78332.65 from 1 records
```