# Test Report: tests/unit/test_graph_generator.py::test_generate_graph_raises_when_no_records_exist

- Test Type: unit
- Outcome: passed

## Actions
Run isolated unit scenario for `tests/unit/test_graph_generator.py::test_generate_graph_raises_when_no_records_exist` with mocked or dummy dependencies.

## Expected Result
The unit under test should return the expected result or raise the expected exception, and all assertions should pass.

## Actual Result
PASS: The scenario passed and all assertions completed successfully.

## Application Logs
```text
INFO     btc_app.FileHandler:file_handler.py:76 Saved 0 BTC records to tests\_tmp\4c1fa361-6d45-47bf-b1aa-a129e6c4495a\bitcoin_prices.json
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\4c1fa361-6d45-47bf-b1aa-a129e6c4495a\bitcoin_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 0 BTC records from tests\_tmp\4c1fa361-6d45-47bf-b1aa-a129e6c4495a\bitcoin_prices.json
ERROR    btc_app.GraphGenerator:graph_generator.py:47 No records found in JSON file: tests\_tmp\4c1fa361-6d45-47bf-b1aa-a129e6c4495a\bitcoin_prices.json
```