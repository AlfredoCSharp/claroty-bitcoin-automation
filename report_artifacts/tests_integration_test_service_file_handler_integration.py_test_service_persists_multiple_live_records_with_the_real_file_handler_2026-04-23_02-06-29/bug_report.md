# Test Report: tests/integration/test_service_file_handler_integration.py::test_service_persists_multiple_live_records_with_the_real_file_handler

- Test Type: integration
- Outcome: passed

## Actions
Collect two live BTC records at different timestamps and save them through the real FileHandler implementation.

## Expected Result
The persisted JSON should load back as two BTCPriceRecord objects with positive prices.

## Actual Result
PASS: Verified expected result. The persisted JSON should load back as two BTCPriceRecord objects with positive prices.

## Application Logs
```text
INFO     btc_app.BTCService:bitcoin_service.py:41 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:41 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.316 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.316 seconds
INFO     btc_app.BTCService:bitcoin_service.py:49 Created BTC record: {'timestamp': '2026-04-22T10:00:00+00:00', 'price_usd': 78507.845}
INFO     btc_app.BTCService:bitcoin_service.py:49 Created BTC record: {'timestamp': '2026-04-22T10:00:00+00:00', 'price_usd': 78507.845}
INFO     btc_app.BTCService:bitcoin_service.py:59 Saving BTC record to tests\_tmp\68180d48-f9b4-4447-aad7-88607c2aac26\btc_prices.json
INFO     btc_app.BTCService:bitcoin_service.py:59 Saving BTC record to tests\_tmp\68180d48-f9b4-4447-aad7-88607c2aac26\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: tests\_tmp\68180d48-f9b4-4447-aad7-88607c2aac26\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: tests\_tmp\68180d48-f9b4-4447-aad7-88607c2aac26\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 1 BTC records to tests\_tmp\68180d48-f9b4-4447-aad7-88607c2aac26\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 1 BTC records to tests\_tmp\68180d48-f9b4-4447-aad7-88607c2aac26\btc_prices.json
INFO     btc_app.BTCService:bitcoin_service.py:72 Persisted BTC record to tests\_tmp\68180d48-f9b4-4447-aad7-88607c2aac26\btc_prices.json
INFO     btc_app.BTCService:bitcoin_service.py:72 Persisted BTC record to tests\_tmp\68180d48-f9b4-4447-aad7-88607c2aac26\btc_prices.json
INFO     btc_app.BTCService:bitcoin_service.py:41 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:41 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.308 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.308 seconds
INFO     btc_app.BTCService:bitcoin_service.py:49 Created BTC record: {'timestamp': '2026-04-22T10:01:00+00:00', 'price_usd': 78507.845}
INFO     btc_app.BTCService:bitcoin_service.py:49 Created BTC record: {'timestamp': '2026-04-22T10:01:00+00:00', 'price_usd': 78507.845}
INFO     btc_app.BTCService:bitcoin_service.py:59 Saving BTC record to tests\_tmp\68180d48-f9b4-4447-aad7-88607c2aac26\btc_prices.json
INFO     btc_app.BTCService:bitcoin_service.py:59 Saving BTC record to tests\_tmp\68180d48-f9b4-4447-aad7-88607c2aac26\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from tests\_tmp\68180d48-f9b4-4447-aad7-88607c2aac26\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from tests\_tmp\68180d48-f9b4-4447-aad7-88607c2aac26\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 2 BTC records to tests\_tmp\68180d48-f9b4-4447-aad7-88607c2aac26\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 2 BTC records to tests\_tmp\68180d48-f9b4-4447-aad7-88607c2aac26\btc_prices.json
INFO     btc_app.BTCService:bitcoin_service.py:72 Persisted BTC record to tests\_tmp\68180d48-f9b4-4447-aad7-88607c2aac26\btc_prices.json
INFO     btc_app.BTCService:bitcoin_service.py:72 Persisted BTC record to tests\_tmp\68180d48-f9b4-4447-aad7-88607c2aac26\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 2 BTC records from tests\_tmp\68180d48-f9b4-4447-aad7-88607c2aac26\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 2 BTC records from tests\_tmp\68180d48-f9b4-4447-aad7-88607c2aac26\btc_prices.json
```