# Test Report: tests/unit/test_graph_generator.py::test_graph_uses_equal_sample_positions_not_real_time_distance

- Test Type: unit
- Outcome: passed

## Actions
Generate a graph from records separated by uneven real-world time gaps and inspect the metadata JSON.

## Expected Result
The metadata should explicitly report equal sample-position plotting so the graph does not visually space points by elapsed real time.

## Actual Result
PASS: Verified expected result. The metadata should explicitly report equal sample-position plotting so the graph does not visually space points by elapsed real time.

## Application Logs
```text
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from tests\_tmp\88dea633-dd53-4713-8f84-b8ceeb29cc64\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from tests\_tmp\88dea633-dd53-4713-8f84-b8ceeb29cc64\unused.json
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to tests\_tmp\88dea633-dd53-4713-8f84-b8ceeb29cc64\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to tests\_tmp\88dea633-dd53-4713-8f84-b8ceeb29cc64\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to tests\_tmp\88dea633-dd53-4713-8f84-b8ceeb29cc64\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to tests\_tmp\88dea633-dd53-4713-8f84-b8ceeb29cc64\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to tests\_tmp\88dea633-dd53-4713-8f84-b8ceeb29cc64\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to tests\_tmp\88dea633-dd53-4713-8f84-b8ceeb29cc64\bitcoin_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 3 evenly spaced sample point(s) at tests\_tmp\88dea633-dd53-4713-8f84-b8ceeb29cc64\bitcoin_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 3 evenly spaced sample point(s) at tests\_tmp\88dea633-dd53-4713-8f84-b8ceeb29cc64\bitcoin_graph.png
```