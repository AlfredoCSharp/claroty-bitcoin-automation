# Test Report: tests/unit/test_collection_logic.py::test_collection_loop_live_once

- Test Type: unit
- Outcome: passed

## Actions
Run the collection loop once against the live API with zero interval and a real FileHandler output path.

## Expected Result
The loop should return one timezone-aware record with a positive price and should not sleep between iterations.

## Actual Result
PASS: Verified expected result. The loop should return one timezone-aware record with a positive price and should not sleep between iterations.

## Application Logs
```text
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.279 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.279 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-22T10:00:00+00:00', 'scheduled_at': '2026-04-22T10:00:00+00:00', 'collected_at': '2026-04-22T10:00:00+00:00', 'price_usd': 76667.195}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-22T10:00:00+00:00', 'scheduled_at': '2026-04-22T10:00:00+00:00', 'collected_at': '2026-04-22T10:00:00+00:00', 'price_usd': 76667.195}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_unit_test_collection_logic.py_test_collection_loop_live_once\run_collection_live.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_unit_test_collection_logic.py_test_collection_loop_live_once\run_collection_live.json
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: test_runs\2026-04-27_21-29-03\generated\tests_unit_test_collection_logic.py_test_collection_loop_live_once\run_collection_live.json
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: test_runs\2026-04-27_21-29-03\generated\tests_unit_test_collection_logic.py_test_collection_loop_live_once\run_collection_live.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 1 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_unit_test_collection_logic.py_test_collection_loop_live_once\run_collection_live.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 1 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_unit_test_collection_logic.py_test_collection_loop_live_once\run_collection_live.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_unit_test_collection_logic.py_test_collection_loop_live_once\run_collection_live.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_unit_test_collection_logic.py_test_collection_loop_live_once\run_collection_live.json
```