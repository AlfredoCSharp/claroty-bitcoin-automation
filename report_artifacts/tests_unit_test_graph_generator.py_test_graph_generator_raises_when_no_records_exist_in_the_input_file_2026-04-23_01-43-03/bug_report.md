# Test Report: tests/unit/test_graph_generator.py::test_graph_generator_raises_when_no_records_exist_in_the_input_file

- Test Type: unit
- Outcome: passed

## Actions
Create an empty BTC JSON file and then generate a graph from it.

## Expected Result
The graph generator should raise ValueError indicating that no records were found.

## Actual Result
PASS: Verified expected result. The graph generator should raise ValueError indicating that no records were found.

## Application Logs
```text
INFO     btc_app.FileHandler:file_handler.py:76 Saved 0 BTC records to tests\_tmp\fcde0172-4031-4dce-a373-b5573382a2d6\bitcoin_prices.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 0 BTC records to tests\_tmp\fcde0172-4031-4dce-a373-b5573382a2d6\bitcoin_prices.json
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\fcde0172-4031-4dce-a373-b5573382a2d6\bitcoin_prices.json
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\fcde0172-4031-4dce-a373-b5573382a2d6\bitcoin_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 0 BTC records from tests\_tmp\fcde0172-4031-4dce-a373-b5573382a2d6\bitcoin_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 0 BTC records from tests\_tmp\fcde0172-4031-4dce-a373-b5573382a2d6\bitcoin_prices.json
ERROR    btc_app.GraphGenerator:graph_generator.py:47 No records found in JSON file: tests\_tmp\fcde0172-4031-4dce-a373-b5573382a2d6\bitcoin_prices.json
ERROR    btc_app.GraphGenerator:graph_generator.py:47 No records found in JSON file: tests\_tmp\fcde0172-4031-4dce-a373-b5573382a2d6\bitcoin_prices.json
```