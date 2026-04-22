# Test Report: tests/test_graph_unit.py::test_graph_generator_raises_for_empty_dataset

- Test Type: unit
- Outcome: passed

## Actions
Run isolated unit scenario for `tests/test_graph_unit.py::test_graph_generator_raises_for_empty_dataset` with mocked or dummy dependencies.

## Expected Result
The unit under test should return the expected result or raise the expected exception, and all assertions should pass.

## Actual Result
PASS: Verified expected result. The unit under test should return the expected result or raise the expected exception, and all assertions should pass.

## Application Logs
```text
INFO     btc_app.FileHandler:file_handler.py:76 Saved 0 BTC records to tests\_tmp\2d3e92d2-169f-4c37-a45c-79af4bdaaab1\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 0 BTC records to tests\_tmp\2d3e92d2-169f-4c37-a45c-79af4bdaaab1\btc_prices.json
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\2d3e92d2-169f-4c37-a45c-79af4bdaaab1\btc_prices.json
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\2d3e92d2-169f-4c37-a45c-79af4bdaaab1\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 0 BTC records from tests\_tmp\2d3e92d2-169f-4c37-a45c-79af4bdaaab1\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 0 BTC records from tests\_tmp\2d3e92d2-169f-4c37-a45c-79af4bdaaab1\btc_prices.json
ERROR    btc_app.GraphGenerator:graph_generator.py:47 No records found in JSON file: tests\_tmp\2d3e92d2-169f-4c37-a45c-79af4bdaaab1\btc_prices.json
ERROR    btc_app.GraphGenerator:graph_generator.py:47 No records found in JSON file: tests\_tmp\2d3e92d2-169f-4c37-a45c-79af4bdaaab1\btc_prices.json
```