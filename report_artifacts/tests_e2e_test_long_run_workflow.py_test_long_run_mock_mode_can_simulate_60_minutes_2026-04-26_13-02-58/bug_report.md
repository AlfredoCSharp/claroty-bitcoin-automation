# Test Report: tests/e2e/test_long_run_workflow.py::test_long_run_mock_mode_can_simulate_60_minutes

- Test Type: e2e
- Outcome: passed

## Actions
Run mock-data scenario for `tests/e2e/test_long_run_workflow.py::test_long_run_mock_mode_can_simulate_60_minutes` to validate simulated edge cases or failure handling.

## Expected Result
The simulated scenario should produce the expected behavior, logs, or exception handling without calling the live API.

## Actual Result
PASS: Verified expected result. The simulated scenario should produce the expected behavior, logs, or exception handling without calling the live API.

## Application Logs
```text
INFO     btc_app.main:main.py:134 Starting BTC collection run
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 1 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 2 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 2 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 3 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 3 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 4 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 4 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 5 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 5 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 6 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 6 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 7 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 7 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 8 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 8 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 9 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 9 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 10 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 10 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 11 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 11 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 12 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 12 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 13 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 13 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 14 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 14 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 15 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 15 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 16 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 16 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 17 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 17 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 18 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 18 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 19 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 19 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 20 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 20 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 21 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 21 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 22 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 22 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 23 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 23 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 24 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 24 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 25 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 25 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 26 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 26 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 27 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 27 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 28 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 28 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 29 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 29 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 30 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 30 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 31 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 31 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 32 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 32 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 33 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 33 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 34 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 34 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 35 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 35 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 36 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 36 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 37 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 37 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 38 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 38 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 39 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 39 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 40 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 40 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 41 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 41 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 42 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 42 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 43 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 43 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 44 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 44 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 45 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 45 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 46 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 46 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 47 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 47 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 48 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 48 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 49 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 49 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 50 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 50 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 51 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 51 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 52 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 52 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 53 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 53 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 54 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 54 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 55 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 55 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 56 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 56 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 57 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 57 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 58 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 58 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 59 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 59 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 60 BTC records to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.main:main.py:153 Generating graph from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 60 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_graph_longrun_mock.png
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_graph_longrun_mock.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_graph_longrun_mock.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 60 evenly spaced sample point(s) at tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_graph_longrun_mock.png
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 60 BTC records from tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.FileHandler:file_handler.py:103 Calculated max BTC price 50059.00 from 60 records
INFO     btc_app.main:main.py:158 Sending email report with graph=tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_graph_longrun_mock.png and json=tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.EmailSender:email_sender.py:88 Preparing BTC report email for receiver@example.com with 2 attachment(s)
INFO     btc_app.EmailSender:email_sender.py:437 Opening SMTP connection to smtp.example.com:587 with timeout=30.0s for email report (attempt 1/3)
INFO     btc_app.EmailSender:email_sender.py:447 Starting TLS for email report
INFO     btc_app.EmailSender:email_sender.py:451 Authenticating SMTP session for email report
INFO     btc_app.EmailSender:email_sender.py:453 Sending SMTP message for email report
INFO     btc_app.EmailSender:email_sender.py:471 Sent email report to receiver@example.com
INFO     btc_app.main:main.py:201 Writing passed run summary for output tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.main:main.py:215 Graph saved to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_graph_longrun_mock.png
INFO     btc_app.main:main.py:216 Max price for run: 50059.0
INFO     btc_app.main:main.py:217 JSON saved to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock.json
INFO     btc_app.main:main.py:218 Run summary saved to tests\_tmp\7a687b3e-9c5b-4ed7-b8a8-1cb68dff4813\btc_prices_longrun_mock_run_summary.json
```