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
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.602 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.602 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-22T10:00:00+00:00', 'scheduled_at': '2026-04-22T10:00:00+00:00', 'collected_at': '2026-04-22T10:01:00+00:00', 'price_usd': 78308.015}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-22T10:00:00+00:00', 'scheduled_at': '2026-04-22T10:00:00+00:00', 'collected_at': '2026-04-22T10:01:00+00:00', 'price_usd': 78308.015}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_prices_smoke.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_prices_smoke.json
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_prices_smoke.json
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_prices_smoke.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 1 BTC records to tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_prices_smoke.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 1 BTC records to tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_prices_smoke.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_prices_smoke.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_prices_smoke.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_prices_smoke.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_prices_smoke.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_prices_smoke.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_prices_smoke.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 2 BTC records to tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_prices_smoke.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 2 BTC records to tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_prices_smoke.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_prices_smoke.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_prices_smoke.json
INFO     btc_app.GraphGenerator:graph_generator.py:48 Starting graph generation from tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_prices_smoke.json
INFO     btc_app.GraphGenerator:graph_generator.py:48 Starting graph generation from tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_prices_smoke.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 2 BTC records from tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_prices_smoke.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 2 BTC records from tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_prices_smoke.json
INFO     btc_app.GraphGenerator:graph_generator.py:135 Saving BTC graph to tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_graph_smoke.png
INFO     btc_app.GraphGenerator:graph_generator.py:135 Saving BTC graph to tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_graph_smoke.png
INFO     btc_app.GraphGenerator:graph_generator.py:174 Saving graph metadata to tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_graph_smoke.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:174 Saving graph metadata to tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_graph_smoke.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:179 Wrote graph metadata to tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_graph_smoke.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:179 Wrote graph metadata to tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_graph_smoke.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:146 Generated BTC graph with 2 points at tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_graph_smoke.png
INFO     btc_app.GraphGenerator:graph_generator.py:146 Generated BTC graph with 2 points at tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_graph_smoke.png
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 2 BTC records from tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_prices_smoke.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 2 BTC records from tests\_tmp\74f20348-10e6-4bd5-89c2-9b28791c57af\btc_prices_smoke.json
INFO     btc_app.FileHandler:file_handler.py:103 Calculated max BTC price 78308.01 from 2 records
INFO     btc_app.FileHandler:file_handler.py:103 Calculated max BTC price 78308.01 from 2 records
```