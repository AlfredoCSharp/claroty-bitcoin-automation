# Test Report: tests/unit/test_graph_generator.py::test_graph_unsorted_records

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
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from tests\_tmp\e4630aee-7c76-4e70-9852-aeb869046458\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from tests\_tmp\e4630aee-7c76-4e70-9852-aeb869046458\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to tests\_tmp\e4630aee-7c76-4e70-9852-aeb869046458\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to tests\_tmp\e4630aee-7c76-4e70-9852-aeb869046458\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to tests\_tmp\e4630aee-7c76-4e70-9852-aeb869046458\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to tests\_tmp\e4630aee-7c76-4e70-9852-aeb869046458\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to tests\_tmp\e4630aee-7c76-4e70-9852-aeb869046458\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to tests\_tmp\e4630aee-7c76-4e70-9852-aeb869046458\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 3 evenly spaced sample point(s) at tests\_tmp\e4630aee-7c76-4e70-9852-aeb869046458\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 3 evenly spaced sample point(s) at tests\_tmp\e4630aee-7c76-4e70-9852-aeb869046458\bitcoin_graph.png
```