# Test Report: tests/live/test_service_file_handler_live.py::test_live_service_persists_records

- Test Type: live
- Outcome: passed

## Actions
Collect two live BTC records at different timestamps and save them through the real FileHandler implementation.

## Expected Result
The persisted JSON should load back as two BTCPriceRecord objects with positive prices.

## Actual Result
PASS: Verified expected result. The persisted JSON should load back as two BTCPriceRecord objects with positive prices.

## Application Logs
```text
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
INFO     btc_app:conftest.py:165 Collecting BTC sample for pytest session artifacts
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=5s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.356 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-22T10:00:00+00:00', 'scheduled_at': '2026-04-22T10:00:00+00:00', 'collected_at': '2026-04-22T10:01:05+00:00', 'price_usd': 76672.535}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_live_test_service_file_handler_live.py_test_live_service_persists_records\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: test_runs\2026-04-27_21-29-03\generated\tests_live_test_service_file_handler_live.py_test_live_service_persists_records\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 1 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_live_test_service_file_handler_live.py_test_live_service_persists_records\btc_prices.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_live_test_service_file_handler_live.py_test_live_service_persists_records\btc_prices.json
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.406 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-27T21:29:24+03:00', 'scheduled_at': '2026-04-27T21:29:24+03:00', 'collected_at': '2026-04-27T21:29:24+03:00', 'price_usd': 76672.535}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\pytest_btc_prices_2026-04-27_18-29-03.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from test_runs\2026-04-27_21-29-03\pytest_btc_prices_2026-04-27_18-29-03.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 2 BTC records to test_runs\2026-04-27_21-29-03\pytest_btc_prices_2026-04-27_18-29-03.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\pytest_btc_prices_2026-04-27_18-29-03.json
INFO     btc_app:conftest.py:168 Collected BTC sample for pytest session artifacts
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.381 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-22T10:01:00+00:00', 'scheduled_at': '2026-04-22T10:01:00+00:00', 'collected_at': '2026-04-22T10:01:05+00:00', 'price_usd': 76672.535}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_live_test_service_file_handler_live.py_test_live_service_persists_records\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_live_test_service_file_handler_live.py_test_live_service_persists_records\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 2 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_live_test_service_file_handler_live.py_test_live_service_persists_records\btc_prices.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_live_test_service_file_handler_live.py_test_live_service_persists_records\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 2 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_live_test_service_file_handler_live.py_test_live_service_persists_records\btc_prices.json
```