# Test Report: tests/unit/test_file_handler.py::test_file_get_max_price

- Test Type: unit
- Outcome: passed

## Actions
Persist several BTCPriceRecord objects with different price values and query get_max_price().

## Expected Result
The file handler should return the maximum price recorded in the stored dataset.

## Actual Result
PASS: Verified expected result. The file handler should return the maximum price recorded in the stored dataset.

## Application Logs
```text
INFO     btc_app.FileHandler:file_handler.py:76 Saved 3 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_unit_test_file_handler.py_test_file_get_max_price\test_btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 3 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_unit_test_file_handler.py_test_file_get_max_price\test_btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 3 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_unit_test_file_handler.py_test_file_get_max_price\test_btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 3 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_unit_test_file_handler.py_test_file_get_max_price\test_btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:103 Calculated max BTC price 54000.00 from 3 records
INFO     btc_app.FileHandler:file_handler.py:103 Calculated max BTC price 54000.00 from 3 records
```