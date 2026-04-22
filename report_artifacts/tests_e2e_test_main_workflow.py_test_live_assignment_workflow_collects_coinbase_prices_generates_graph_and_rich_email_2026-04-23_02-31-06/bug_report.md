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
INFO     btc_app.main:main.py:134 Starting BTC collection run
INFO     btc_app.main:main.py:87 Starting collection loop for 5.00 seconds with interval 1.00 seconds
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.472 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-23T02:30:57+03:00', 'scheduled_at': '2026-04-23T02:30:57+03:00', 'collected_at': '2026-04-23T02:30:58+03:00', 'price_usd': 78310.755}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 1 BTC records to tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_prices_assignment_live.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_prices_assignment_live.json
INFO     btc_app.main:main.py:97 Collected BTC record: {'timestamp': '2026-04-23T02:30:57+03:00', 'scheduled_at': '2026-04-23T02:30:57+03:00', 'collected_at': '2026-04-23T02:30:58+03:00', 'price_usd': 78310.755}
INFO     btc_app.main:main.py:100 Waiting 1.0 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.427 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-23T02:30:58+03:00', 'scheduled_at': '2026-04-23T02:30:58+03:00', 'collected_at': '2026-04-23T02:30:59+03:00', 'price_usd': 78310.755}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 2 BTC records to tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_prices_assignment_live.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_prices_assignment_live.json
INFO     btc_app.main:main.py:97 Collected BTC record: {'timestamp': '2026-04-23T02:30:58+03:00', 'scheduled_at': '2026-04-23T02:30:58+03:00', 'collected_at': '2026-04-23T02:30:59+03:00', 'price_usd': 78310.755}
INFO     btc_app.main:main.py:100 Waiting 1.0 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.373 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-23T02:30:59+03:00', 'scheduled_at': '2026-04-23T02:30:59+03:00', 'collected_at': '2026-04-23T02:31:01+03:00', 'price_usd': 78310.755}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 2 BTC records from tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 3 BTC records to tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_prices_assignment_live.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_prices_assignment_live.json
INFO     btc_app.main:main.py:97 Collected BTC record: {'timestamp': '2026-04-23T02:30:59+03:00', 'scheduled_at': '2026-04-23T02:30:59+03:00', 'collected_at': '2026-04-23T02:31:01+03:00', 'price_usd': 78310.755}
INFO     btc_app.main:main.py:100 Waiting 1.0 seconds before the next collection cycle
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 1.447 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-23T02:31:00+03:00', 'scheduled_at': '2026-04-23T02:31:00+03:00', 'collected_at': '2026-04-23T02:31:03+03:00', 'price_usd': 78310.755}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 3 BTC records from tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 4 BTC records to tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_prices_assignment_live.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_prices_assignment_live.json
INFO     btc_app.main:main.py:97 Collected BTC record: {'timestamp': '2026-04-23T02:31:00+03:00', 'scheduled_at': '2026-04-23T02:31:00+03:00', 'collected_at': '2026-04-23T02:31:03+03:00', 'price_usd': 78310.755}
INFO     btc_app.main:main.py:100 Waiting 1.0 seconds before the next collection cycle
INFO     btc_app:conftest.py:111 Collecting BTC sample for pytest session artifacts
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/1, timeout=5s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.374 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-23T02:31:04+03:00', 'scheduled_at': '2026-04-23T02:31:04+03:00', 'collected_at': '2026-04-23T02:31:04+03:00', 'price_usd': 78310.755}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to pytest_btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 36 BTC records from pytest_btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 37 BTC records to pytest_btc_prices.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to pytest_btc_prices.json
INFO     btc_app:conftest.py:114 Collected BTC sample for pytest session artifacts
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 1.464 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-23T02:31:01+03:00', 'scheduled_at': '2026-04-23T02:31:01+03:00', 'collected_at': '2026-04-23T02:31:06+03:00', 'price_usd': 78310.755}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 4 BTC records from tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 5 BTC records to tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_prices_assignment_live.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_prices_assignment_live.json
INFO     btc_app.main:main.py:97 Collected BTC record: {'timestamp': '2026-04-23T02:31:01+03:00', 'scheduled_at': '2026-04-23T02:31:01+03:00', 'collected_at': '2026-04-23T02:31:06+03:00', 'price_usd': 78310.755}
INFO     btc_app.main:main.py:103 Completed collection loop with 5 record(s)
INFO     btc_app.main:main.py:153 Generating graph from tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_prices_assignment_live.json
INFO     btc_app.GraphGenerator:graph_generator.py:48 Starting graph generation from tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 5 BTC records from tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_prices_assignment_live.json
INFO     btc_app.GraphGenerator:graph_generator.py:135 Saving BTC graph to tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_graph_assignment_live.png
INFO     btc_app.GraphGenerator:graph_generator.py:174 Saving graph metadata to tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_graph_assignment_live.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:179 Wrote graph metadata to tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_graph_assignment_live.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:146 Generated BTC graph with 5 points at tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_graph_assignment_live.png
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 5 BTC records from tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_prices_assignment_live.json
INFO     btc_app.FileHandler:file_handler.py:103 Calculated max BTC price 78310.76 from 5 records
INFO     btc_app.main:main.py:158 Sending email report with graph=tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_graph_assignment_live.png and json=tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_prices_assignment_live.json
INFO     btc_app.EmailSender:email_sender.py:77 Preparing BTC report email for receiver@example.com with 2 attachment(s)
INFO     btc_app.EmailSender:email_sender.py:409 Opening SMTP connection to smtp.example.com:587 with timeout=15s for email report
INFO     btc_app.EmailSender:email_sender.py:417 Starting TLS for email report
INFO     btc_app.EmailSender:email_sender.py:419 Authenticating SMTP session for email report
INFO     btc_app.EmailSender:email_sender.py:421 Sending SMTP message for email report
INFO     btc_app.EmailSender:email_sender.py:427 Sent email report to receiver@example.com
INFO     btc_app.main:main.py:201 Writing passed run summary for output tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_prices_assignment_live.json
INFO     btc_app.main:main.py:215 Graph saved to tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_graph_assignment_live.png
INFO     btc_app.main:main.py:216 Max price for run: 78310.755
INFO     btc_app.main:main.py:217 JSON saved to tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_prices_assignment_live.json
INFO     btc_app.main:main.py:218 Run summary saved to tests\_tmp\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\btc_prices_assignment_live_run_summary.json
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
    "graph_file": "tests\\_tmp\\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\\btc_graph_assignment_live.png",
    "graph_metadata_file": "tests\\_tmp\\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\\btc_graph_assignment_live.meta.json",
    "max_price_usd": 78310.755,
    "output_file": "tests\\_tmp\\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\\btc_prices_assignment_live.json",
    "records_collected": 5,
    "run_summary_file": "tests\\_tmp\\ca8597f6-54c1-4c49-a1c8-f7d87f01231b\\btc_prices_assignment_live_run_summary.json"
}
```