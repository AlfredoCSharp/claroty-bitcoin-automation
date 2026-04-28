# Test Report: tests/e2e/test_main_workflow.py::test_live_assignment_workflow

- Test Type: e2e
- Outcome: passed

## Actions
Call the live Coinbase spot-price endpoint repeatedly through the real workflow, persist each BTC/USD sample to JSON at the configured interval, generate the BPI graph at the end of the run, and compose the rich HTML email report.

## Expected Result
The workflow should collect one or more live BTC/USD samples, persist them to JSON, generate the graph and graph metadata, and produce an email whose HTML shows the max Bitcoin price and generated graph in the top section.

## Actual Result
PASS: The live Coinbase workflow collected BTC/USD spot data, saved each sample to JSON, generated the graph, and produced a rich HTML email showing the max Bitcoin price and graph.

## Application Logs
```text
INFO     btc_app.main:main.py:138 Starting BTC collection run in test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00
INFO     btc_app.main:main.py:89 Starting collection loop for 5.00 seconds with interval 1.00 seconds
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.253 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-28T15:40:32+03:00', 'scheduled_at': '2026-04-28T15:40:32+03:00', 'collected_at': '2026-04-28T15:40:32+03:00', 'price_usd': 76304.705}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 1 BTC records to test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_prices_assignment_live.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_prices_assignment_live.json
INFO     btc_app.main:main.py:99 Collected BTC record: {'timestamp': '2026-04-28T15:40:32+03:00', 'scheduled_at': '2026-04-28T15:40:32+03:00', 'collected_at': '2026-04-28T15:40:32+03:00', 'price_usd': 76304.705}
INFO     btc_app.main:main.py:102 Waiting 1.0 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.355 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-28T15:40:33+03:00', 'scheduled_at': '2026-04-28T15:40:33+03:00', 'collected_at': '2026-04-28T15:40:34+03:00', 'price_usd': 76304.705}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 2 BTC records to test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_prices_assignment_live.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_prices_assignment_live.json
INFO     btc_app.main:main.py:99 Collected BTC record: {'timestamp': '2026-04-28T15:40:33+03:00', 'scheduled_at': '2026-04-28T15:40:33+03:00', 'collected_at': '2026-04-28T15:40:34+03:00', 'price_usd': 76304.705}
INFO     btc_app.main:main.py:102 Waiting 1.0 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.277 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-28T15:40:34+03:00', 'scheduled_at': '2026-04-28T15:40:34+03:00', 'collected_at': '2026-04-28T15:40:35+03:00', 'price_usd': 76304.705}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 2 BTC records from test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 3 BTC records to test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_prices_assignment_live.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_prices_assignment_live.json
INFO     btc_app.main:main.py:99 Collected BTC record: {'timestamp': '2026-04-28T15:40:34+03:00', 'scheduled_at': '2026-04-28T15:40:34+03:00', 'collected_at': '2026-04-28T15:40:35+03:00', 'price_usd': 76304.705}
INFO     btc_app.main:main.py:102 Waiting 1.0 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.314 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-28T15:40:35+03:00', 'scheduled_at': '2026-04-28T15:40:35+03:00', 'collected_at': '2026-04-28T15:40:36+03:00', 'price_usd': 76307.905}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 3 BTC records from test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 4 BTC records to test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_prices_assignment_live.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_prices_assignment_live.json
INFO     btc_app.main:main.py:99 Collected BTC record: {'timestamp': '2026-04-28T15:40:35+03:00', 'scheduled_at': '2026-04-28T15:40:35+03:00', 'collected_at': '2026-04-28T15:40:36+03:00', 'price_usd': 76307.905}
INFO     btc_app.main:main.py:102 Waiting 1.0 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.399 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-28T15:40:36+03:00', 'scheduled_at': '2026-04-28T15:40:36+03:00', 'collected_at': '2026-04-28T15:40:38+03:00', 'price_usd': 76304.705}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 4 BTC records from test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 5 BTC records to test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_prices_assignment_live.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_prices_assignment_live.json
INFO     btc_app.main:main.py:99 Collected BTC record: {'timestamp': '2026-04-28T15:40:36+03:00', 'scheduled_at': '2026-04-28T15:40:36+03:00', 'collected_at': '2026-04-28T15:40:38+03:00', 'price_usd': 76304.705}
INFO     btc_app.main:main.py:105 Completed collection loop with 5 record(s)
INFO     btc_app.main:main.py:158 Generating graph from test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_prices_assignment_live.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 5 BTC records from test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_prices_assignment_live.json
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 5 evenly spaced sample point(s) at test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_graph.png
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 5 BTC records from test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:103 Calculated max BTC price 76307.90 from 5 records
INFO     btc_app.main:main.py:163 Sending email report with graph=test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_graph.png and json=test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_prices_assignment_live.json
INFO     btc_app.EmailSender:email_sender.py:88 Preparing BTC report email for receiver@example.com with 2 attachment(s)
INFO     btc_app.EmailSender:email_sender.py:437 Opening SMTP connection to smtp.example.com:587 with timeout=30.0s for email report (attempt 1/3)
INFO     btc_app.EmailSender:email_sender.py:447 Starting TLS for email report
INFO     btc_app.EmailSender:email_sender.py:451 Authenticating SMTP session for email report
INFO     btc_app.EmailSender:email_sender.py:453 Sending SMTP message for email report
INFO     btc_app.EmailSender:email_sender.py:471 Sent email report to receiver@example.com
INFO     btc_app.main:main.py:206 Writing passed run summary for output test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_prices_assignment_live.json
INFO     btc_app.main:main.py:220 Graph saved to test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_graph.png
INFO     btc_app.main:main.py:221 Max price for run: 76307.905
INFO     btc_app.main:main.py:222 JSON saved to test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_prices_assignment_live.json
INFO     btc_app.main:main.py:223 Run summary saved to test_runs\2026-04-28_15-40-18\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\test_runs\2026-04-22_10-00-00\btc_prices_assignment_live_run_summary.json
```

## Request JSON
```json
{
    "coinbase_endpoint": "https://api.coinbase.com/v2/prices/BTC-USD/spot",
    "duration_seconds": 5.0,
    "interval_seconds": 1.0
}
```

## Response JSON
```json
{
    "graph_file": "test_runs\\2026-04-28_15-40-18\\generated\\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\\test_runs\\2026-04-22_10-00-00\\btc_graph.png",
    "graph_metadata_file": "test_runs\\2026-04-28_15-40-18\\generated\\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\\test_runs\\2026-04-22_10-00-00\\btc_graph.meta.json",
    "max_price_usd": 76307.905,
    "output_file": "test_runs\\2026-04-28_15-40-18\\generated\\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\\test_runs\\2026-04-22_10-00-00\\btc_prices_assignment_live.json",
    "records_collected": 5,
    "run_summary_file": "test_runs\\2026-04-28_15-40-18\\generated\\tests_e2e_test_main_workflow.py_test_live_assignment_workflow\\test_runs\\2026-04-22_10-00-00\\btc_prices_assignment_live_run_summary.json"
}
```