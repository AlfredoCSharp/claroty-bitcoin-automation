# Test Report: tests/integration/test_assignment_requirement_workflow.py::test_assignment_requirement_workflow

- Test Type: integration
- Outcome: passed

## Actions
Run the collection loop with a real BTC client using a fake HTTP GET session, persist each minute-sample to JSON for one hour, and then generate the graph from the saved dataset.

## Expected Result
The workflow should perform HTTP GET requests to the BTC endpoint, save 60 BTC/USD records to JSON at one-minute intervals, and generate a non-empty BPI graph artifact at the end.

## Actual Result
PASS: Verified expected result. The workflow should perform HTTP GET requests to the BTC endpoint, save 60 BTC/USD records to JSON at one-minute intervals, and generate a non-empty BPI graph artifact at the end.

## Application Logs
```text
INFO     btc_app.assignment_requirement_workflow_test:main.py:89 Starting collection loop for 3600.00 seconds with interval 60.00 seconds
INFO     btc_app.assignment_requirement_workflow_test:main.py:89 Starting collection loop for 3600.00 seconds with interval 60.00 seconds
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:00:00+00:00', 'scheduled_at': '2026-04-25T10:00:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50001.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:00:00+00:00', 'scheduled_at': '2026-04-25T10:00:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50001.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 1 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 1 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:00:00+00:00', 'scheduled_at': '2026-04-25T10:00:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50001.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:00:00+00:00', 'scheduled_at': '2026-04-25T10:00:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50001.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:01:00+00:00', 'scheduled_at': '2026-04-25T10:01:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50002.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:01:00+00:00', 'scheduled_at': '2026-04-25T10:01:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50002.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 2 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 2 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:01:00+00:00', 'scheduled_at': '2026-04-25T10:01:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50002.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:01:00+00:00', 'scheduled_at': '2026-04-25T10:01:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50002.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:02:00+00:00', 'scheduled_at': '2026-04-25T10:02:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50003.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:02:00+00:00', 'scheduled_at': '2026-04-25T10:02:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50003.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 2 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 2 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 3 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 3 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:02:00+00:00', 'scheduled_at': '2026-04-25T10:02:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50003.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:02:00+00:00', 'scheduled_at': '2026-04-25T10:02:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50003.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:03:00+00:00', 'scheduled_at': '2026-04-25T10:03:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50004.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:03:00+00:00', 'scheduled_at': '2026-04-25T10:03:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50004.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 3 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 3 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 4 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 4 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:03:00+00:00', 'scheduled_at': '2026-04-25T10:03:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50004.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:03:00+00:00', 'scheduled_at': '2026-04-25T10:03:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50004.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:04:00+00:00', 'scheduled_at': '2026-04-25T10:04:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50005.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:04:00+00:00', 'scheduled_at': '2026-04-25T10:04:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50005.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 4 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 4 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 5 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 5 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:04:00+00:00', 'scheduled_at': '2026-04-25T10:04:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50005.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:04:00+00:00', 'scheduled_at': '2026-04-25T10:04:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50005.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:05:00+00:00', 'scheduled_at': '2026-04-25T10:05:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50006.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:05:00+00:00', 'scheduled_at': '2026-04-25T10:05:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50006.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 5 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 5 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 6 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 6 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:05:00+00:00', 'scheduled_at': '2026-04-25T10:05:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50006.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:05:00+00:00', 'scheduled_at': '2026-04-25T10:05:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50006.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:06:00+00:00', 'scheduled_at': '2026-04-25T10:06:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50007.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:06:00+00:00', 'scheduled_at': '2026-04-25T10:06:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50007.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 6 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 6 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 7 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 7 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:06:00+00:00', 'scheduled_at': '2026-04-25T10:06:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50007.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:06:00+00:00', 'scheduled_at': '2026-04-25T10:06:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50007.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:07:00+00:00', 'scheduled_at': '2026-04-25T10:07:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50008.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:07:00+00:00', 'scheduled_at': '2026-04-25T10:07:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50008.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 7 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 7 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 8 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 8 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:07:00+00:00', 'scheduled_at': '2026-04-25T10:07:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50008.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:07:00+00:00', 'scheduled_at': '2026-04-25T10:07:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50008.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:08:00+00:00', 'scheduled_at': '2026-04-25T10:08:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50009.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:08:00+00:00', 'scheduled_at': '2026-04-25T10:08:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50009.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 8 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 8 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 9 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 9 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:08:00+00:00', 'scheduled_at': '2026-04-25T10:08:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50009.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:08:00+00:00', 'scheduled_at': '2026-04-25T10:08:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50009.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:09:00+00:00', 'scheduled_at': '2026-04-25T10:09:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50010.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:09:00+00:00', 'scheduled_at': '2026-04-25T10:09:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50010.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 9 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 9 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 10 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 10 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:09:00+00:00', 'scheduled_at': '2026-04-25T10:09:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50010.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:09:00+00:00', 'scheduled_at': '2026-04-25T10:09:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50010.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:10:00+00:00', 'scheduled_at': '2026-04-25T10:10:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50011.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:10:00+00:00', 'scheduled_at': '2026-04-25T10:10:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50011.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 10 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 10 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 11 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 11 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:10:00+00:00', 'scheduled_at': '2026-04-25T10:10:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50011.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:10:00+00:00', 'scheduled_at': '2026-04-25T10:10:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50011.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:11:00+00:00', 'scheduled_at': '2026-04-25T10:11:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50012.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:11:00+00:00', 'scheduled_at': '2026-04-25T10:11:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50012.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 11 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 11 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 12 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 12 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:11:00+00:00', 'scheduled_at': '2026-04-25T10:11:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50012.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:11:00+00:00', 'scheduled_at': '2026-04-25T10:11:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50012.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:12:00+00:00', 'scheduled_at': '2026-04-25T10:12:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50013.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:12:00+00:00', 'scheduled_at': '2026-04-25T10:12:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50013.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 12 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 12 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 13 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 13 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:12:00+00:00', 'scheduled_at': '2026-04-25T10:12:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50013.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:12:00+00:00', 'scheduled_at': '2026-04-25T10:12:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50013.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:13:00+00:00', 'scheduled_at': '2026-04-25T10:13:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50014.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:13:00+00:00', 'scheduled_at': '2026-04-25T10:13:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50014.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 13 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 13 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 14 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 14 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:13:00+00:00', 'scheduled_at': '2026-04-25T10:13:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50014.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:13:00+00:00', 'scheduled_at': '2026-04-25T10:13:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50014.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:14:00+00:00', 'scheduled_at': '2026-04-25T10:14:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50015.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:14:00+00:00', 'scheduled_at': '2026-04-25T10:14:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50015.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 14 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 14 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 15 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 15 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:14:00+00:00', 'scheduled_at': '2026-04-25T10:14:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50015.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:14:00+00:00', 'scheduled_at': '2026-04-25T10:14:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50015.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:15:00+00:00', 'scheduled_at': '2026-04-25T10:15:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50016.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:15:00+00:00', 'scheduled_at': '2026-04-25T10:15:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50016.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 15 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 15 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 16 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 16 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:15:00+00:00', 'scheduled_at': '2026-04-25T10:15:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50016.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:15:00+00:00', 'scheduled_at': '2026-04-25T10:15:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50016.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:16:00+00:00', 'scheduled_at': '2026-04-25T10:16:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50017.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:16:00+00:00', 'scheduled_at': '2026-04-25T10:16:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50017.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 16 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 16 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 17 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 17 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:16:00+00:00', 'scheduled_at': '2026-04-25T10:16:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50017.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:16:00+00:00', 'scheduled_at': '2026-04-25T10:16:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50017.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:17:00+00:00', 'scheduled_at': '2026-04-25T10:17:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50018.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:17:00+00:00', 'scheduled_at': '2026-04-25T10:17:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50018.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 17 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 17 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 18 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 18 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:17:00+00:00', 'scheduled_at': '2026-04-25T10:17:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50018.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:17:00+00:00', 'scheduled_at': '2026-04-25T10:17:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50018.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:18:00+00:00', 'scheduled_at': '2026-04-25T10:18:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50019.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:18:00+00:00', 'scheduled_at': '2026-04-25T10:18:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50019.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 18 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 18 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 19 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 19 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:18:00+00:00', 'scheduled_at': '2026-04-25T10:18:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50019.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:18:00+00:00', 'scheduled_at': '2026-04-25T10:18:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50019.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:19:00+00:00', 'scheduled_at': '2026-04-25T10:19:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50020.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:19:00+00:00', 'scheduled_at': '2026-04-25T10:19:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50020.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 19 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 19 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 20 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 20 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:19:00+00:00', 'scheduled_at': '2026-04-25T10:19:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50020.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:19:00+00:00', 'scheduled_at': '2026-04-25T10:19:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50020.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:20:00+00:00', 'scheduled_at': '2026-04-25T10:20:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50021.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:20:00+00:00', 'scheduled_at': '2026-04-25T10:20:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50021.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 20 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 20 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 21 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 21 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:20:00+00:00', 'scheduled_at': '2026-04-25T10:20:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50021.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:20:00+00:00', 'scheduled_at': '2026-04-25T10:20:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50021.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:21:00+00:00', 'scheduled_at': '2026-04-25T10:21:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50022.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:21:00+00:00', 'scheduled_at': '2026-04-25T10:21:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50022.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 21 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 21 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 22 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 22 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:21:00+00:00', 'scheduled_at': '2026-04-25T10:21:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50022.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:21:00+00:00', 'scheduled_at': '2026-04-25T10:21:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50022.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:22:00+00:00', 'scheduled_at': '2026-04-25T10:22:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50023.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:22:00+00:00', 'scheduled_at': '2026-04-25T10:22:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50023.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 22 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 22 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 23 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 23 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:22:00+00:00', 'scheduled_at': '2026-04-25T10:22:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50023.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:22:00+00:00', 'scheduled_at': '2026-04-25T10:22:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50023.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:23:00+00:00', 'scheduled_at': '2026-04-25T10:23:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50024.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:23:00+00:00', 'scheduled_at': '2026-04-25T10:23:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50024.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 23 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 23 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 24 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 24 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:23:00+00:00', 'scheduled_at': '2026-04-25T10:23:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50024.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:23:00+00:00', 'scheduled_at': '2026-04-25T10:23:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50024.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:24:00+00:00', 'scheduled_at': '2026-04-25T10:24:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50025.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:24:00+00:00', 'scheduled_at': '2026-04-25T10:24:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50025.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 24 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 24 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 25 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 25 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:24:00+00:00', 'scheduled_at': '2026-04-25T10:24:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50025.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:24:00+00:00', 'scheduled_at': '2026-04-25T10:24:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50025.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:25:00+00:00', 'scheduled_at': '2026-04-25T10:25:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50026.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:25:00+00:00', 'scheduled_at': '2026-04-25T10:25:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50026.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 25 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 25 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 26 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 26 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:25:00+00:00', 'scheduled_at': '2026-04-25T10:25:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50026.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:25:00+00:00', 'scheduled_at': '2026-04-25T10:25:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50026.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:26:00+00:00', 'scheduled_at': '2026-04-25T10:26:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50027.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:26:00+00:00', 'scheduled_at': '2026-04-25T10:26:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50027.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 26 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 26 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 27 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 27 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:26:00+00:00', 'scheduled_at': '2026-04-25T10:26:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50027.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:26:00+00:00', 'scheduled_at': '2026-04-25T10:26:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50027.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:27:00+00:00', 'scheduled_at': '2026-04-25T10:27:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50028.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:27:00+00:00', 'scheduled_at': '2026-04-25T10:27:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50028.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 27 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 27 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 28 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 28 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:27:00+00:00', 'scheduled_at': '2026-04-25T10:27:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50028.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:27:00+00:00', 'scheduled_at': '2026-04-25T10:27:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50028.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:28:00+00:00', 'scheduled_at': '2026-04-25T10:28:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50029.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:28:00+00:00', 'scheduled_at': '2026-04-25T10:28:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50029.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 28 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 28 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 29 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 29 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:28:00+00:00', 'scheduled_at': '2026-04-25T10:28:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50029.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:28:00+00:00', 'scheduled_at': '2026-04-25T10:28:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50029.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:29:00+00:00', 'scheduled_at': '2026-04-25T10:29:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50030.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:29:00+00:00', 'scheduled_at': '2026-04-25T10:29:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50030.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 29 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 29 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 30 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 30 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:29:00+00:00', 'scheduled_at': '2026-04-25T10:29:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50030.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:29:00+00:00', 'scheduled_at': '2026-04-25T10:29:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50030.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:30:00+00:00', 'scheduled_at': '2026-04-25T10:30:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50031.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:30:00+00:00', 'scheduled_at': '2026-04-25T10:30:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50031.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 30 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 30 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 31 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 31 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:30:00+00:00', 'scheduled_at': '2026-04-25T10:30:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50031.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:30:00+00:00', 'scheduled_at': '2026-04-25T10:30:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50031.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:31:00+00:00', 'scheduled_at': '2026-04-25T10:31:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50032.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:31:00+00:00', 'scheduled_at': '2026-04-25T10:31:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50032.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 31 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 31 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 32 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 32 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:31:00+00:00', 'scheduled_at': '2026-04-25T10:31:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50032.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:31:00+00:00', 'scheduled_at': '2026-04-25T10:31:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50032.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:32:00+00:00', 'scheduled_at': '2026-04-25T10:32:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50033.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:32:00+00:00', 'scheduled_at': '2026-04-25T10:32:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50033.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 32 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 32 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 33 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 33 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:32:00+00:00', 'scheduled_at': '2026-04-25T10:32:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50033.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:32:00+00:00', 'scheduled_at': '2026-04-25T10:32:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50033.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:33:00+00:00', 'scheduled_at': '2026-04-25T10:33:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50034.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:33:00+00:00', 'scheduled_at': '2026-04-25T10:33:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50034.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 33 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 33 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 34 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 34 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:33:00+00:00', 'scheduled_at': '2026-04-25T10:33:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50034.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:33:00+00:00', 'scheduled_at': '2026-04-25T10:33:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50034.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:34:00+00:00', 'scheduled_at': '2026-04-25T10:34:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50035.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:34:00+00:00', 'scheduled_at': '2026-04-25T10:34:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50035.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 34 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 34 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 35 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 35 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:34:00+00:00', 'scheduled_at': '2026-04-25T10:34:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50035.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:34:00+00:00', 'scheduled_at': '2026-04-25T10:34:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50035.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:35:00+00:00', 'scheduled_at': '2026-04-25T10:35:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50036.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:35:00+00:00', 'scheduled_at': '2026-04-25T10:35:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50036.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 35 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 35 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 36 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 36 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:35:00+00:00', 'scheduled_at': '2026-04-25T10:35:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50036.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:35:00+00:00', 'scheduled_at': '2026-04-25T10:35:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50036.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:36:00+00:00', 'scheduled_at': '2026-04-25T10:36:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50037.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:36:00+00:00', 'scheduled_at': '2026-04-25T10:36:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50037.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 36 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 36 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 37 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 37 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:36:00+00:00', 'scheduled_at': '2026-04-25T10:36:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50037.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:36:00+00:00', 'scheduled_at': '2026-04-25T10:36:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50037.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:37:00+00:00', 'scheduled_at': '2026-04-25T10:37:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50038.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:37:00+00:00', 'scheduled_at': '2026-04-25T10:37:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50038.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 37 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 37 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 38 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 38 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:37:00+00:00', 'scheduled_at': '2026-04-25T10:37:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50038.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:37:00+00:00', 'scheduled_at': '2026-04-25T10:37:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50038.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:38:00+00:00', 'scheduled_at': '2026-04-25T10:38:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50039.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:38:00+00:00', 'scheduled_at': '2026-04-25T10:38:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50039.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 38 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 38 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 39 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 39 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:38:00+00:00', 'scheduled_at': '2026-04-25T10:38:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50039.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:38:00+00:00', 'scheduled_at': '2026-04-25T10:38:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50039.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:39:00+00:00', 'scheduled_at': '2026-04-25T10:39:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50040.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:39:00+00:00', 'scheduled_at': '2026-04-25T10:39:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50040.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 39 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 39 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 40 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 40 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:39:00+00:00', 'scheduled_at': '2026-04-25T10:39:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50040.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:39:00+00:00', 'scheduled_at': '2026-04-25T10:39:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50040.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:40:00+00:00', 'scheduled_at': '2026-04-25T10:40:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50041.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:40:00+00:00', 'scheduled_at': '2026-04-25T10:40:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50041.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 40 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 40 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 41 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 41 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:40:00+00:00', 'scheduled_at': '2026-04-25T10:40:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50041.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:40:00+00:00', 'scheduled_at': '2026-04-25T10:40:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50041.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:41:00+00:00', 'scheduled_at': '2026-04-25T10:41:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50042.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:41:00+00:00', 'scheduled_at': '2026-04-25T10:41:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50042.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 41 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 41 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 42 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 42 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:41:00+00:00', 'scheduled_at': '2026-04-25T10:41:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50042.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:41:00+00:00', 'scheduled_at': '2026-04-25T10:41:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50042.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:42:00+00:00', 'scheduled_at': '2026-04-25T10:42:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50043.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:42:00+00:00', 'scheduled_at': '2026-04-25T10:42:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50043.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 42 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 42 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 43 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 43 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:42:00+00:00', 'scheduled_at': '2026-04-25T10:42:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50043.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:42:00+00:00', 'scheduled_at': '2026-04-25T10:42:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50043.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:43:00+00:00', 'scheduled_at': '2026-04-25T10:43:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50044.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:43:00+00:00', 'scheduled_at': '2026-04-25T10:43:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50044.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 43 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 43 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 44 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 44 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:43:00+00:00', 'scheduled_at': '2026-04-25T10:43:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50044.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:43:00+00:00', 'scheduled_at': '2026-04-25T10:43:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50044.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:44:00+00:00', 'scheduled_at': '2026-04-25T10:44:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50045.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:44:00+00:00', 'scheduled_at': '2026-04-25T10:44:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50045.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 44 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 44 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 45 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 45 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:44:00+00:00', 'scheduled_at': '2026-04-25T10:44:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50045.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:44:00+00:00', 'scheduled_at': '2026-04-25T10:44:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50045.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:45:00+00:00', 'scheduled_at': '2026-04-25T10:45:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50046.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:45:00+00:00', 'scheduled_at': '2026-04-25T10:45:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50046.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 45 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 45 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 46 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 46 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:45:00+00:00', 'scheduled_at': '2026-04-25T10:45:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50046.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:45:00+00:00', 'scheduled_at': '2026-04-25T10:45:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50046.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:46:00+00:00', 'scheduled_at': '2026-04-25T10:46:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50047.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:46:00+00:00', 'scheduled_at': '2026-04-25T10:46:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50047.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 46 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 46 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 47 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 47 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:46:00+00:00', 'scheduled_at': '2026-04-25T10:46:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50047.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:46:00+00:00', 'scheduled_at': '2026-04-25T10:46:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50047.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:47:00+00:00', 'scheduled_at': '2026-04-25T10:47:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50048.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:47:00+00:00', 'scheduled_at': '2026-04-25T10:47:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50048.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 47 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 47 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 48 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 48 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:47:00+00:00', 'scheduled_at': '2026-04-25T10:47:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50048.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:47:00+00:00', 'scheduled_at': '2026-04-25T10:47:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50048.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:48:00+00:00', 'scheduled_at': '2026-04-25T10:48:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50049.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:48:00+00:00', 'scheduled_at': '2026-04-25T10:48:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50049.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 48 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 48 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 49 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 49 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:48:00+00:00', 'scheduled_at': '2026-04-25T10:48:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50049.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:48:00+00:00', 'scheduled_at': '2026-04-25T10:48:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50049.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:49:00+00:00', 'scheduled_at': '2026-04-25T10:49:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50050.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:49:00+00:00', 'scheduled_at': '2026-04-25T10:49:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50050.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 49 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 49 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 50 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 50 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:49:00+00:00', 'scheduled_at': '2026-04-25T10:49:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50050.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:49:00+00:00', 'scheduled_at': '2026-04-25T10:49:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50050.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:50:00+00:00', 'scheduled_at': '2026-04-25T10:50:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50051.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:50:00+00:00', 'scheduled_at': '2026-04-25T10:50:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50051.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 50 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 50 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 51 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 51 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:50:00+00:00', 'scheduled_at': '2026-04-25T10:50:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50051.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:50:00+00:00', 'scheduled_at': '2026-04-25T10:50:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50051.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:51:00+00:00', 'scheduled_at': '2026-04-25T10:51:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50052.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:51:00+00:00', 'scheduled_at': '2026-04-25T10:51:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50052.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 51 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 51 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 52 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 52 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:51:00+00:00', 'scheduled_at': '2026-04-25T10:51:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50052.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:51:00+00:00', 'scheduled_at': '2026-04-25T10:51:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50052.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:52:00+00:00', 'scheduled_at': '2026-04-25T10:52:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50053.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:52:00+00:00', 'scheduled_at': '2026-04-25T10:52:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50053.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 52 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 52 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 53 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 53 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:52:00+00:00', 'scheduled_at': '2026-04-25T10:52:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50053.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:52:00+00:00', 'scheduled_at': '2026-04-25T10:52:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50053.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:53:00+00:00', 'scheduled_at': '2026-04-25T10:53:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50054.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:53:00+00:00', 'scheduled_at': '2026-04-25T10:53:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50054.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 53 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 53 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 54 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 54 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:53:00+00:00', 'scheduled_at': '2026-04-25T10:53:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50054.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:53:00+00:00', 'scheduled_at': '2026-04-25T10:53:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50054.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:54:00+00:00', 'scheduled_at': '2026-04-25T10:54:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50055.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:54:00+00:00', 'scheduled_at': '2026-04-25T10:54:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50055.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 54 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 54 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 55 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 55 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:54:00+00:00', 'scheduled_at': '2026-04-25T10:54:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50055.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:54:00+00:00', 'scheduled_at': '2026-04-25T10:54:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50055.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:55:00+00:00', 'scheduled_at': '2026-04-25T10:55:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50056.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:55:00+00:00', 'scheduled_at': '2026-04-25T10:55:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50056.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 55 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 55 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 56 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 56 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:55:00+00:00', 'scheduled_at': '2026-04-25T10:55:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50056.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:55:00+00:00', 'scheduled_at': '2026-04-25T10:55:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50056.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:56:00+00:00', 'scheduled_at': '2026-04-25T10:56:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50057.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:56:00+00:00', 'scheduled_at': '2026-04-25T10:56:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50057.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 56 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 56 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 57 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 57 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:56:00+00:00', 'scheduled_at': '2026-04-25T10:56:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50057.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:56:00+00:00', 'scheduled_at': '2026-04-25T10:56:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50057.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:57:00+00:00', 'scheduled_at': '2026-04-25T10:57:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50058.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:57:00+00:00', 'scheduled_at': '2026-04-25T10:57:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50058.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 57 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 57 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 58 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 58 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:57:00+00:00', 'scheduled_at': '2026-04-25T10:57:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50058.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:57:00+00:00', 'scheduled_at': '2026-04-25T10:57:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50058.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:58:00+00:00', 'scheduled_at': '2026-04-25T10:58:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50059.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:58:00+00:00', 'scheduled_at': '2026-04-25T10:58:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50059.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 58 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 58 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 59 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 59 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:58:00+00:00', 'scheduled_at': '2026-04-25T10:58:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50059.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:58:00+00:00', 'scheduled_at': '2026-04-25T10:58:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50059.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.assignment_requirement_workflow_test:main.py:102 Waiting 60 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:59:00+00:00', 'scheduled_at': '2026-04-25T10:59:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50060.0}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-25T10:59:00+00:00', 'scheduled_at': '2026-04-25T10:59:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50060.0}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 59 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 59 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 60 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 60 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:59:00+00:00', 'scheduled_at': '2026-04-25T10:59:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50060.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:99 Collected BTC record: {'timestamp': '2026-04-25T10:59:00+00:00', 'scheduled_at': '2026-04-25T10:59:00+00:00', 'collected_at': '2026-04-25T10:00:00+00:00', 'price_usd': 50060.0}
INFO     btc_app.assignment_requirement_workflow_test:main.py:105 Completed collection loop with 60 record(s)
INFO     btc_app.assignment_requirement_workflow_test:main.py:105 Completed collection loop with 60 record(s)
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 60 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 60 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_prices_assignment_requirement.json
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_graph_assignment_requirement.png
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_graph_assignment_requirement.png
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_graph_assignment_requirement.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_graph_assignment_requirement.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_graph_assignment_requirement.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_graph_assignment_requirement.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 60 evenly spaced sample point(s) at test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_graph_assignment_requirement.png
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 60 evenly spaced sample point(s) at test_runs\2026-04-27_21-29-03\generated\tests_integration_test_assignment_requirement_workflow.py_test_assignment_requirement_workflow\btc_graph_assignment_requirement.png
```