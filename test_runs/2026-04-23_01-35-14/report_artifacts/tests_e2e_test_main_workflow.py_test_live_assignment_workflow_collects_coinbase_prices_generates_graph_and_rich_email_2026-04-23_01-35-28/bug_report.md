# Test Report: tests/e2e/test_main_workflow.py::test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email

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
INFO     btc_app.main:main.py:130 Starting BTC collection run
INFO     btc_app.main:main.py:84 Starting collection loop for 5.00 seconds with interval 1.00 seconds
INFO     btc_app.BTCService:bitcoin_service.py:41 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.404 seconds
INFO     btc_app.BTCService:bitcoin_service.py:49 Created BTC record: {'timestamp': '2026-04-23T01:35:23+03:00', 'price_usd': 78515.955}
INFO     btc_app.BTCService:bitcoin_service.py:59 Saving BTC record to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 1 BTC records to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_prices_assignment_live.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Persisted BTC record to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_prices_assignment_live.json
INFO     btc_app.main:main.py:94 Collected BTC record: {'timestamp': '2026-04-23T01:35:23+03:00', 'price_usd': 78515.955}
INFO     btc_app.main:main.py:96 Waiting 1.0 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:41 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.320 seconds
INFO     btc_app.BTCService:bitcoin_service.py:49 Created BTC record: {'timestamp': '2026-04-23T01:35:24+03:00', 'price_usd': 78515.955}
INFO     btc_app.BTCService:bitcoin_service.py:59 Saving BTC record to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 2 BTC records to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_prices_assignment_live.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Persisted BTC record to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_prices_assignment_live.json
INFO     btc_app.main:main.py:94 Collected BTC record: {'timestamp': '2026-04-23T01:35:24+03:00', 'price_usd': 78515.955}
INFO     btc_app.main:main.py:96 Waiting 1.0 seconds before the next collection cycle
INFO     btc_app:conftest.py:111 Collecting BTC sample for pytest session artifacts
INFO     btc_app.BTCService:bitcoin_service.py:41 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=5s)
INFO     btc_app.BTCService:bitcoin_service.py:41 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.387 seconds
INFO     btc_app.BTCService:bitcoin_service.py:49 Created BTC record: {'timestamp': '2026-04-23T01:35:26+03:00', 'price_usd': 78558.945}
INFO     btc_app.BTCService:bitcoin_service.py:59 Saving BTC record to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\pytest_btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\pytest_btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 2 BTC records to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\pytest_btc_prices.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Persisted BTC record to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\pytest_btc_prices.json
INFO     btc_app:conftest.py:114 Collected BTC sample for pytest session artifacts
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.325 seconds
INFO     btc_app.BTCService:bitcoin_service.py:49 Created BTC record: {'timestamp': '2026-04-23T01:35:26+03:00', 'price_usd': 78558.945}
INFO     btc_app.BTCService:bitcoin_service.py:59 Saving BTC record to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 2 BTC records from E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 3 BTC records to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_prices_assignment_live.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Persisted BTC record to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_prices_assignment_live.json
INFO     btc_app.main:main.py:94 Collected BTC record: {'timestamp': '2026-04-23T01:35:26+03:00', 'price_usd': 78558.945}
INFO     btc_app.main:main.py:96 Waiting 1.0 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:41 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.395 seconds
INFO     btc_app.BTCService:bitcoin_service.py:49 Created BTC record: {'timestamp': '2026-04-23T01:35:27+03:00', 'price_usd': 78565.225}
INFO     btc_app.BTCService:bitcoin_service.py:59 Saving BTC record to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 3 BTC records from E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 4 BTC records to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_prices_assignment_live.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Persisted BTC record to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_prices_assignment_live.json
INFO     btc_app.main:main.py:94 Collected BTC record: {'timestamp': '2026-04-23T01:35:27+03:00', 'price_usd': 78565.225}
INFO     btc_app.main:main.py:96 Waiting 1.0 seconds before the next collection cycle
INFO     btc_app.main:main.py:99 Completed collection loop with 4 record(s)
INFO     btc_app.main:main.py:149 Generating graph from E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_prices_assignment_live.json
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 4 BTC records from E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_prices_assignment_live.json
INFO     btc_app.GraphGenerator:graph_generator.py:94 Saving BTC graph to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_graph_assignment_live.png
INFO     btc_app.GraphGenerator:graph_generator.py:126 Saving graph metadata to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_graph_assignment_live.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:131 Wrote graph metadata to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_graph_assignment_live.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:103 Generated BTC graph with 4 points at E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_graph_assignment_live.png
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 4 BTC records from E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:103 Calculated max BTC price 78565.23 from 4 records
INFO     btc_app.main:main.py:154 Sending email report with graph=E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_graph_assignment_live.png and json=E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_prices_assignment_live.json
INFO     btc_app.EmailSender:email_sender.py:77 Preparing BTC report email for receiver@example.com with 2 attachment(s)
INFO     btc_app.EmailSender:email_sender.py:409 Opening SMTP connection to smtp.example.com:587 with timeout=15s for email report
INFO     btc_app.EmailSender:email_sender.py:417 Starting TLS for email report
INFO     btc_app.EmailSender:email_sender.py:419 Authenticating SMTP session for email report
INFO     btc_app.EmailSender:email_sender.py:421 Sending SMTP message for email report
INFO     btc_app.EmailSender:email_sender.py:427 Sent email report to receiver@example.com
INFO     btc_app.main:main.py:197 Writing passed run summary for output E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_prices_assignment_live.json
INFO     btc_app.main:main.py:211 Graph saved to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_graph_assignment_live.png
INFO     btc_app.main:main.py:212 Max price for run: 78565.225
INFO     btc_app.main:main.py:213 JSON saved to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_prices_assignment_live.json
INFO     btc_app.main:main.py:214 Run summary saved to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\btc_prices_assignment_live_run_summary.json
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
    "graph_file": "E:\\claroty-bitcoin-automation\\test_runs\\2026-04-23_01-35-14\\generated\\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\\btc_graph_assignment_live.png",
    "graph_metadata_file": "E:\\claroty-bitcoin-automation\\test_runs\\2026-04-23_01-35-14\\generated\\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\\btc_graph_assignment_live.meta.json",
    "max_price_usd": 78565.225,
    "output_file": "E:\\claroty-bitcoin-automation\\test_runs\\2026-04-23_01-35-14\\generated\\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\\btc_prices_assignment_live.json",
    "records_collected": 4,
    "run_summary_file": "E:\\claroty-bitcoin-automation\\test_runs\\2026-04-23_01-35-14\\generated\\tests_e2e_test_main_workflow.py_test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email\\btc_prices_assignment_live_run_summary.json"
}
```