# Test Report: tests/integration/test_service_file_handler_integration.py::test_service_persists_multiple_records_with_real_file_handler

- Test Type: integration
- Outcome: passed

## Actions
Run local integration scenario for `tests/integration/test_service_file_handler_integration.py::test_service_persists_multiple_records_with_real_file_handler` using real component collaboration and local files.

## Expected Result
The connected local components should interact correctly and produce the expected local artifacts or persisted data.

## Actual Result
PASS: Verified expected result. The connected local components should interact correctly and produce the expected local artifacts or persisted data.

## Application Logs
```text
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-26T10:00:00+00:00', 'scheduled_at': '2026-04-26T10:00:00+00:00', 'collected_at': '2026-04-26T10:00:01+00:00', 'price_usd': 50000.0}
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-26T10:01:00+00:00', 'scheduled_at': '2026-04-26T10:01:00+00:00', 'collected_at': '2026-04-26T10:01:01+00:00', 'price_usd': 50025.5}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\b2cdce17-0f0a-4d71-a9d3-ef8356f11ef6\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: tests\_tmp\b2cdce17-0f0a-4d71-a9d3-ef8356f11ef6\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 1 BTC records to tests\_tmp\b2cdce17-0f0a-4d71-a9d3-ef8356f11ef6\btc_prices.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\b2cdce17-0f0a-4d71-a9d3-ef8356f11ef6\btc_prices.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\b2cdce17-0f0a-4d71-a9d3-ef8356f11ef6\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from tests\_tmp\b2cdce17-0f0a-4d71-a9d3-ef8356f11ef6\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 2 BTC records to tests\_tmp\b2cdce17-0f0a-4d71-a9d3-ef8356f11ef6\btc_prices.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\b2cdce17-0f0a-4d71-a9d3-ef8356f11ef6\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 2 BTC records from tests\_tmp\b2cdce17-0f0a-4d71-a9d3-ef8356f11ef6\btc_prices.json
```