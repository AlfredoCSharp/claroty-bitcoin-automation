# Test Report: tests/live/test_local_pipeline_live.py::test_live_pipeline_artifacts

- Test Type: live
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
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.269 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-22T10:00:00+00:00', 'scheduled_at': '2026-04-22T10:00:00+00:00', 'collected_at': '2026-04-22T10:00:00+00:00', 'price_usd': 76672.535}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_live_test_local_pipeline_live.py_test_live_pipeline_artifacts\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: test_runs\2026-04-27_21-29-03\generated\tests_live_test_local_pipeline_live.py_test_live_pipeline_artifacts\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 1 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_live_test_local_pipeline_live.py_test_live_pipeline_artifacts\btc_prices.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_live_test_local_pipeline_live.py_test_live_pipeline_artifacts\btc_prices.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-27_21-29-03\generated\tests_live_test_local_pipeline_live.py_test_live_pipeline_artifacts\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_live_test_local_pipeline_live.py_test_live_pipeline_artifacts\btc_prices.json
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to test_runs\2026-04-27_21-29-03\generated\tests_live_test_local_pipeline_live.py_test_live_pipeline_artifacts\btc_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to test_runs\2026-04-27_21-29-03\generated\tests_live_test_local_pipeline_live.py_test_live_pipeline_artifacts\btc_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to test_runs\2026-04-27_21-29-03\generated\tests_live_test_local_pipeline_live.py_test_live_pipeline_artifacts\btc_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 1 evenly spaced sample point(s) at test_runs\2026-04-27_21-29-03\generated\tests_live_test_local_pipeline_live.py_test_live_pipeline_artifacts\btc_graph.png
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_live_test_local_pipeline_live.py_test_live_pipeline_artifacts\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:103 Calculated max BTC price 76672.54 from 1 records
```