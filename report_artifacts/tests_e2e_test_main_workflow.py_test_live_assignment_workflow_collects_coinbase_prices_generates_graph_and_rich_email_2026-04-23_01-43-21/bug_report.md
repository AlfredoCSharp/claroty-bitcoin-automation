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
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.391 seconds
INFO     btc_app.BTCService:bitcoin_service.py:49 Created BTC record: {'timestamp': '2026-04-23T01:43:15+03:00', 'price_usd': 78591.805}
INFO     btc_app.BTCService:bitcoin_service.py:59 Saving BTC record to tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 1 BTC records to tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_prices_assignment_live.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Persisted BTC record to tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_prices_assignment_live.json
INFO     btc_app.main:main.py:94 Collected BTC record: {'timestamp': '2026-04-23T01:43:15+03:00', 'price_usd': 78591.805}
INFO     btc_app.main:main.py:96 Waiting 1.0 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:41 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.323 seconds
INFO     btc_app.BTCService:bitcoin_service.py:49 Created BTC record: {'timestamp': '2026-04-23T01:43:17+03:00', 'price_usd': 78591.805}
INFO     btc_app.BTCService:bitcoin_service.py:59 Saving BTC record to tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 2 BTC records to tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_prices_assignment_live.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Persisted BTC record to tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_prices_assignment_live.json
INFO     btc_app.main:main.py:94 Collected BTC record: {'timestamp': '2026-04-23T01:43:17+03:00', 'price_usd': 78591.805}
INFO     btc_app.main:main.py:96 Waiting 1.0 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:41 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.372 seconds
INFO     btc_app.BTCService:bitcoin_service.py:49 Created BTC record: {'timestamp': '2026-04-23T01:43:18+03:00', 'price_usd': 78602.745}
INFO     btc_app.BTCService:bitcoin_service.py:59 Saving BTC record to tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 2 BTC records from tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 3 BTC records to tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_prices_assignment_live.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Persisted BTC record to tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_prices_assignment_live.json
INFO     btc_app.main:main.py:94 Collected BTC record: {'timestamp': '2026-04-23T01:43:18+03:00', 'price_usd': 78602.745}
INFO     btc_app.main:main.py:96 Waiting 1.0 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:41 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.733 seconds
INFO     btc_app.BTCService:bitcoin_service.py:49 Created BTC record: {'timestamp': '2026-04-23T01:43:20+03:00', 'price_usd': 78591.805}
INFO     btc_app.BTCService:bitcoin_service.py:59 Saving BTC record to tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 3 BTC records from tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 4 BTC records to tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_prices_assignment_live.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Persisted BTC record to tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_prices_assignment_live.json
INFO     btc_app.main:main.py:94 Collected BTC record: {'timestamp': '2026-04-23T01:43:20+03:00', 'price_usd': 78591.805}
INFO     btc_app.main:main.py:96 Waiting 1.0 seconds before the next collection cycle
INFO     btc_app:conftest.py:111 Collecting BTC sample for pytest session artifacts
INFO     btc_app.BTCService:bitcoin_service.py:41 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=5s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.291 seconds
INFO     btc_app.BTCService:bitcoin_service.py:49 Created BTC record: {'timestamp': '2026-04-23T01:43:20+03:00', 'price_usd': 78591.805}
INFO     btc_app.BTCService:bitcoin_service.py:59 Saving BTC record to pytest_btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 24 BTC records from pytest_btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 25 BTC records to pytest_btc_prices.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Persisted BTC record to pytest_btc_prices.json
INFO     btc_app:conftest.py:114 Collected BTC sample for pytest session artifacts
INFO     btc_app.main:main.py:99 Completed collection loop with 4 record(s)
INFO     btc_app.main:main.py:149 Generating graph from tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_prices_assignment_live.json
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 4 BTC records from tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_prices_assignment_live.json
INFO     btc_app.GraphGenerator:graph_generator.py:94 Saving BTC graph to tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_graph_assignment_live.png
INFO     btc_app.GraphGenerator:graph_generator.py:126 Saving graph metadata to tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_graph_assignment_live.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:131 Wrote graph metadata to tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_graph_assignment_live.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:103 Generated BTC graph with 4 points at tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_graph_assignment_live.png
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 4 BTC records from tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:103 Calculated max BTC price 78602.74 from 4 records
INFO     btc_app.main:main.py:154 Sending email report with graph=tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_graph_assignment_live.png and json=tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_prices_assignment_live.json
INFO     btc_app.EmailSender:email_sender.py:77 Preparing BTC report email for receiver@example.com with 2 attachment(s)
INFO     btc_app.EmailSender:email_sender.py:409 Opening SMTP connection to smtp.example.com:587 with timeout=15s for email report
INFO     btc_app.EmailSender:email_sender.py:417 Starting TLS for email report
INFO     btc_app.EmailSender:email_sender.py:419 Authenticating SMTP session for email report
INFO     btc_app.EmailSender:email_sender.py:421 Sending SMTP message for email report
INFO     btc_app.EmailSender:email_sender.py:427 Sent email report to receiver@example.com
INFO     btc_app.main:main.py:197 Writing passed run summary for output tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_prices_assignment_live.json
INFO     btc_app.main:main.py:211 Graph saved to tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_graph_assignment_live.png
INFO     btc_app.main:main.py:212 Max price for run: 78602.745
INFO     btc_app.main:main.py:213 JSON saved to tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_prices_assignment_live.json
INFO     btc_app.main:main.py:214 Run summary saved to tests\_tmp\f82ef466-79ec-45a5-890c-754c62ab9df7\btc_prices_assignment_live_run_summary.json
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
    "graph_file": "tests\\_tmp\\f82ef466-79ec-45a5-890c-754c62ab9df7\\btc_graph_assignment_live.png",
    "graph_metadata_file": "tests\\_tmp\\f82ef466-79ec-45a5-890c-754c62ab9df7\\btc_graph_assignment_live.meta.json",
    "max_price_usd": 78602.745,
    "output_file": "tests\\_tmp\\f82ef466-79ec-45a5-890c-754c62ab9df7\\btc_prices_assignment_live.json",
    "records_collected": 4,
    "run_summary_file": "tests\\_tmp\\f82ef466-79ec-45a5-890c-754c62ab9df7\\btc_prices_assignment_live_run_summary.json"
}
```