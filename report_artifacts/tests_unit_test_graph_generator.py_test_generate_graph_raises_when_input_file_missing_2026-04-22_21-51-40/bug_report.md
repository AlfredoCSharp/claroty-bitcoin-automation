# Test Report: tests/unit/test_graph_generator.py::test_generate_graph_raises_when_input_file_missing

- Test Type: unit
- Outcome: passed

## Actions
Run isolated unit scenario for `tests/unit/test_graph_generator.py::test_generate_graph_raises_when_input_file_missing` with mocked or dummy dependencies.

## Expected Result
The unit under test should return the expected result or raise the expected exception, and all assertions should pass.

## Actual Result
PASS: The scenario passed and all assertions completed successfully.

## Application Logs
```text
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\5f89d2e0-a2c7-4fa9-a0eb-2be49d075638\missing_file.json
ERROR    btc_app.GraphGenerator:graph_generator.py:40 Input file does not exist: tests\_tmp\5f89d2e0-a2c7-4fa9-a0eb-2be49d075638\missing_file.json
```