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
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\58c6a635-99ff-4995-8811-53115e61623e\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\58c6a635-99ff-4995-8811-53115e61623e\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:94 Saving BTC graph to tests\_tmp\58c6a635-99ff-4995-8811-53115e61623e\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:94 Saving BTC graph to tests\_tmp\58c6a635-99ff-4995-8811-53115e61623e\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:126 Saving graph metadata to tests\_tmp\58c6a635-99ff-4995-8811-53115e61623e\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:126 Saving graph metadata to tests\_tmp\58c6a635-99ff-4995-8811-53115e61623e\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:131 Wrote graph metadata to tests\_tmp\58c6a635-99ff-4995-8811-53115e61623e\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:131 Wrote graph metadata to tests\_tmp\58c6a635-99ff-4995-8811-53115e61623e\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:103 Generated BTC graph with 3 points at tests\_tmp\58c6a635-99ff-4995-8811-53115e61623e\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:103 Generated BTC graph with 3 points at tests\_tmp\58c6a635-99ff-4995-8811-53115e61623e\bitcoin_graph.png
```