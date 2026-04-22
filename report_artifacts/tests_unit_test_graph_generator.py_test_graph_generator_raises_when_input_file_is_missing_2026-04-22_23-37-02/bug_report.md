# Test Report: tests/unit/test_graph_generator.py::test_graph_generator_raises_when_input_file_is_missing

- Test Type: unit
- Outcome: passed

## Actions
Run GraphGenerator.generate_graph() with an input path that does not exist.

## Expected Result
The graph generator should raise FileNotFoundError before attempting to render a chart.

## Actual Result
PASS: Verified expected result. The graph generator should raise FileNotFoundError before attempting to render a chart.

## Application Logs
```text
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\9521ab62-86df-42fd-aedd-d17844285561\missing_file.json
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\9521ab62-86df-42fd-aedd-d17844285561\missing_file.json
ERROR    btc_app.GraphGenerator:graph_generator.py:40 Input file does not exist: tests\_tmp\9521ab62-86df-42fd-aedd-d17844285561\missing_file.json
ERROR    btc_app.GraphGenerator:graph_generator.py:40 Input file does not exist: tests\_tmp\9521ab62-86df-42fd-aedd-d17844285561\missing_file.json
```