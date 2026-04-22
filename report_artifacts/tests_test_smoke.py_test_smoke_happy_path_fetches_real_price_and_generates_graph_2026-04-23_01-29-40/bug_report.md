# Test Report: tests/test_smoke.py::test_smoke_happy_path_fetches_real_price_and_generates_graph

- Test Type: integration
- Outcome: passed

## Actions
Run local integration scenario for `tests/test_smoke.py::test_smoke_happy_path_fetches_real_price_and_generates_graph` using real Coinbase API data plus real local component collaboration.

## Expected Result
The test should successfully use live Coinbase BTC data and still satisfy the local assertions and artifact checks.

## Actual Result
PASS: Verified expected result. The test should successfully use live Coinbase BTC data and still satisfy the local assertions and artifact checks.

## Application Logs
```text
INFO     btc_app.BTCService:bitcoin_service.py:41 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:41 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.311 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.311 seconds
INFO     btc_app.BTCService:bitcoin_service.py:49 Created BTC record: {'timestamp': '2026-04-22T10:00:00+00:00', 'price_usd': 78584.495}
INFO     btc_app.BTCService:bitcoin_service.py:49 Created BTC record: {'timestamp': '2026-04-22T10:00:00+00:00', 'price_usd': 78584.495}
INFO     btc_app.BTCService:bitcoin_service.py:59 Saving BTC record to tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_prices_smoke.json
INFO     btc_app.BTCService:bitcoin_service.py:59 Saving BTC record to tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_prices_smoke.json
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_prices_smoke.json
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_prices_smoke.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 1 BTC records to tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_prices_smoke.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 1 BTC records to tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_prices_smoke.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Persisted BTC record to tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_prices_smoke.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Persisted BTC record to tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_prices_smoke.json
INFO     btc_app.BTCService:bitcoin_service.py:59 Saving BTC record to tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_prices_smoke.json
INFO     btc_app.BTCService:bitcoin_service.py:59 Saving BTC record to tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_prices_smoke.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_prices_smoke.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_prices_smoke.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 2 BTC records to tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_prices_smoke.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 2 BTC records to tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_prices_smoke.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Persisted BTC record to tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_prices_smoke.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Persisted BTC record to tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_prices_smoke.json
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_prices_smoke.json
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_prices_smoke.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 2 BTC records from tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_prices_smoke.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 2 BTC records from tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_prices_smoke.json
INFO     btc_app.GraphGenerator:graph_generator.py:94 Saving BTC graph to tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_graph_smoke.png
INFO     btc_app.GraphGenerator:graph_generator.py:94 Saving BTC graph to tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_graph_smoke.png
INFO     btc_app.GraphGenerator:graph_generator.py:126 Saving graph metadata to tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_graph_smoke.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:126 Saving graph metadata to tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_graph_smoke.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:131 Wrote graph metadata to tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_graph_smoke.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:131 Wrote graph metadata to tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_graph_smoke.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:103 Generated BTC graph with 2 points at tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_graph_smoke.png
INFO     btc_app.GraphGenerator:graph_generator.py:103 Generated BTC graph with 2 points at tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_graph_smoke.png
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 2 BTC records from tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_prices_smoke.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 2 BTC records from tests\_tmp\eeb9aa67-c733-4b94-87a3-2afd7fdc81f0\btc_prices_smoke.json
INFO     btc_app.FileHandler:file_handler.py:103 Calculated max BTC price 78584.49 from 2 records
INFO     btc_app.FileHandler:file_handler.py:103 Calculated max BTC price 78584.49 from 2 records
```