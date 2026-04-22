# Test Report: tests/unit/test_graph_generator.py::test_graph_generator_creates_output_file_from_unsorted_domain_records

- Test Type: unit
- Outcome: passed

## Actions
Provide unsorted BTCPriceRecord objects through the file handler and generate the graph artifact.

## Expected Result
The graph generator should sort the data, create the PNG file, create metadata, and return the output path.

## Actual Result
PASS: Verified expected result. The graph generator should sort the data, create the PNG file, create metadata, and return the output path.

## Application Logs
```text
INFO     btc_app.GraphGenerator:graph_generator.py:48 Starting graph generation from tests\_tmp\ec0ad0f5-6af1-43fa-a0d5-a8cfa48b1a14\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:48 Starting graph generation from tests\_tmp\ec0ad0f5-6af1-43fa-a0d5-a8cfa48b1a14\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:135 Saving BTC graph to tests\_tmp\ec0ad0f5-6af1-43fa-a0d5-a8cfa48b1a14\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:135 Saving BTC graph to tests\_tmp\ec0ad0f5-6af1-43fa-a0d5-a8cfa48b1a14\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:174 Saving graph metadata to tests\_tmp\ec0ad0f5-6af1-43fa-a0d5-a8cfa48b1a14\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:174 Saving graph metadata to tests\_tmp\ec0ad0f5-6af1-43fa-a0d5-a8cfa48b1a14\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:179 Wrote graph metadata to tests\_tmp\ec0ad0f5-6af1-43fa-a0d5-a8cfa48b1a14\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:179 Wrote graph metadata to tests\_tmp\ec0ad0f5-6af1-43fa-a0d5-a8cfa48b1a14\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:146 Generated BTC graph with 3 points at tests\_tmp\ec0ad0f5-6af1-43fa-a0d5-a8cfa48b1a14\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:146 Generated BTC graph with 3 points at tests\_tmp\ec0ad0f5-6af1-43fa-a0d5-a8cfa48b1a14\bitcoin_graph.png
```