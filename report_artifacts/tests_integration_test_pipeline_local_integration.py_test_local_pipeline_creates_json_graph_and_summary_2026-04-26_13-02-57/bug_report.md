# Test Report: tests/integration/test_pipeline_local_integration.py::test_local_pipeline_creates_json_graph_and_summary

- Test Type: integration
- Outcome: passed

## Actions
Run local integration scenario for `tests/integration/test_pipeline_local_integration.py::test_local_pipeline_creates_json_graph_and_summary` using real component collaboration and local files.

## Expected Result
The connected local components should interact correctly and produce the expected local artifacts or persisted data.

## Actual Result
PASS: Verified expected result. The connected local components should interact correctly and produce the expected local artifacts or persisted data.

## Application Logs
```text
INFO     btc_app.main:main.py:134 Starting BTC collection run
INFO     btc_app.main:main.py:87 Starting collection loop for 60.00 seconds with interval 0.00 seconds
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status <Mock name='mock.status_code' id='3117506906160'> in 0.000 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-26T13:00:00+03:00', 'scheduled_at': '2026-04-26T13:00:00+03:00', 'collected_at': '2026-04-26T13:02:57+03:00', 'price_usd': 50000.12}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\49313357-1961-4833-9fb6-4719a9261d07\btc_prices_pipeline_local.json
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: tests\_tmp\49313357-1961-4833-9fb6-4719a9261d07\btc_prices_pipeline_local.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 1 BTC records to tests\_tmp\49313357-1961-4833-9fb6-4719a9261d07\btc_prices_pipeline_local.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\49313357-1961-4833-9fb6-4719a9261d07\btc_prices_pipeline_local.json
INFO     btc_app.main:main.py:97 Collected BTC record: {'timestamp': '2026-04-26T13:00:00+03:00', 'scheduled_at': '2026-04-26T13:00:00+03:00', 'collected_at': '2026-04-26T13:02:57+03:00', 'price_usd': 50000.12}
INFO     btc_app.main:main.py:103 Completed collection loop with 1 record(s)
INFO     btc_app.main:main.py:153 Generating graph from tests\_tmp\49313357-1961-4833-9fb6-4719a9261d07\btc_prices_pipeline_local.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from tests\_tmp\49313357-1961-4833-9fb6-4719a9261d07\btc_prices_pipeline_local.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from tests\_tmp\49313357-1961-4833-9fb6-4719a9261d07\btc_prices_pipeline_local.json
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to tests\_tmp\49313357-1961-4833-9fb6-4719a9261d07\btc_graph_pipeline_local.png
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to tests\_tmp\49313357-1961-4833-9fb6-4719a9261d07\btc_graph_pipeline_local.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to tests\_tmp\49313357-1961-4833-9fb6-4719a9261d07\btc_graph_pipeline_local.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 1 evenly spaced sample point(s) at tests\_tmp\49313357-1961-4833-9fb6-4719a9261d07\btc_graph_pipeline_local.png
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from tests\_tmp\49313357-1961-4833-9fb6-4719a9261d07\btc_prices_pipeline_local.json
INFO     btc_app.FileHandler:file_handler.py:103 Calculated max BTC price 50000.12 from 1 records
INFO     btc_app.main:main.py:158 Sending email report with graph=tests\_tmp\49313357-1961-4833-9fb6-4719a9261d07\btc_graph_pipeline_local.png and json=tests\_tmp\49313357-1961-4833-9fb6-4719a9261d07\btc_prices_pipeline_local.json
INFO     btc_app.EmailSender:email_sender.py:88 Preparing BTC report email for receiver@example.com with 2 attachment(s)
INFO     btc_app.EmailSender:email_sender.py:437 Opening SMTP connection to smtp.example.com:587 with timeout=30.0s for email report (attempt 1/3)
INFO     btc_app.EmailSender:email_sender.py:447 Starting TLS for email report
INFO     btc_app.EmailSender:email_sender.py:451 Authenticating SMTP session for email report
INFO     btc_app.EmailSender:email_sender.py:453 Sending SMTP message for email report
INFO     btc_app.EmailSender:email_sender.py:471 Sent email report to receiver@example.com
INFO     btc_app.main:main.py:201 Writing passed run summary for output tests\_tmp\49313357-1961-4833-9fb6-4719a9261d07\btc_prices_pipeline_local.json
INFO     btc_app.main:main.py:215 Graph saved to tests\_tmp\49313357-1961-4833-9fb6-4719a9261d07\btc_graph_pipeline_local.png
INFO     btc_app.main:main.py:216 Max price for run: 50000.12
INFO     btc_app.main:main.py:217 JSON saved to tests\_tmp\49313357-1961-4833-9fb6-4719a9261d07\btc_prices_pipeline_local.json
INFO     btc_app.main:main.py:218 Run summary saved to tests\_tmp\49313357-1961-4833-9fb6-4719a9261d07\btc_prices_pipeline_local_run_summary.json
```