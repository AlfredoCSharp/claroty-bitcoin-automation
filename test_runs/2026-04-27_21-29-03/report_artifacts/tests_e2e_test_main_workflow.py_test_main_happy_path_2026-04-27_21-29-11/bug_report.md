# Test Report: tests/e2e/test_main_workflow.py::test_main_happy_path

- Test Type: e2e
- Outcome: passed

## Actions
Run main.main() for a one-minute collection window using the live API, real local files, a real graph generator, and a fake SMTP transport.

## Expected Result
The workflow should exit successfully, create the JSON file, create the graph file, write the run summary, and send at least one email message.

## Actual Result
PASS: Verified expected result. The workflow should exit successfully, create the JSON file, create the graph file, write the run summary, and send at least one email message.

## Application Logs
```text
INFO     btc_app.main:main.py:138 Starting BTC collection run in test_runs\2026-04-27_21-29-03\generated\tests_e2e_test_main_workflow.py_test_main_happy_path\test_runs\2026-04-22_10-00-00
INFO     btc_app.main:main.py:89 Starting collection loop for 60.00 seconds with interval 0.00 seconds
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.262 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-22T13:00:00+03:00', 'scheduled_at': '2026-04-22T13:00:00+03:00', 'collected_at': '2026-04-27T21:29:11+03:00', 'price_usd': 76663.995}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to test_runs\2026-04-27_21-29-03\generated\tests_e2e_test_main_workflow.py_test_main_happy_path\test_runs\2026-04-22_10-00-00\btc_prices_e2e.json
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: test_runs\2026-04-27_21-29-03\generated\tests_e2e_test_main_workflow.py_test_main_happy_path\test_runs\2026-04-22_10-00-00\btc_prices_e2e.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 1 BTC records to test_runs\2026-04-27_21-29-03\generated\tests_e2e_test_main_workflow.py_test_main_happy_path\test_runs\2026-04-22_10-00-00\btc_prices_e2e.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to test_runs\2026-04-27_21-29-03\generated\tests_e2e_test_main_workflow.py_test_main_happy_path\test_runs\2026-04-22_10-00-00\btc_prices_e2e.json
INFO     btc_app.main:main.py:99 Collected BTC record: {'timestamp': '2026-04-22T13:00:00+03:00', 'scheduled_at': '2026-04-22T13:00:00+03:00', 'collected_at': '2026-04-27T21:29:11+03:00', 'price_usd': 76663.995}
INFO     btc_app.main:main.py:105 Completed collection loop with 1 record(s)
INFO     btc_app.main:main.py:158 Generating graph from test_runs\2026-04-27_21-29-03\generated\tests_e2e_test_main_workflow.py_test_main_happy_path\test_runs\2026-04-22_10-00-00\btc_prices_e2e.json
INFO     btc_app.GraphGenerator:graph_generator.py:53 Starting graph generation from test_runs\2026-04-27_21-29-03\generated\tests_e2e_test_main_workflow.py_test_main_happy_path\test_runs\2026-04-22_10-00-00\btc_prices_e2e.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_e2e_test_main_workflow.py_test_main_happy_path\test_runs\2026-04-22_10-00-00\btc_prices_e2e.json
INFO     btc_app.GraphGenerator:graph_generator.py:151 Saving BTC graph to test_runs\2026-04-27_21-29-03\generated\tests_e2e_test_main_workflow.py_test_main_happy_path\test_runs\2026-04-22_10-00-00\btc_graph.png
INFO     btc_app.GraphGenerator:graph_generator.py:224 Saving graph metadata to test_runs\2026-04-27_21-29-03\generated\tests_e2e_test_main_workflow.py_test_main_happy_path\test_runs\2026-04-22_10-00-00\btc_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:229 Wrote graph metadata to test_runs\2026-04-27_21-29-03\generated\tests_e2e_test_main_workflow.py_test_main_happy_path\test_runs\2026-04-22_10-00-00\btc_graph.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:162 Generated BTC graph with 1 evenly spaced sample point(s) at test_runs\2026-04-27_21-29-03\generated\tests_e2e_test_main_workflow.py_test_main_happy_path\test_runs\2026-04-22_10-00-00\btc_graph.png
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from test_runs\2026-04-27_21-29-03\generated\tests_e2e_test_main_workflow.py_test_main_happy_path\test_runs\2026-04-22_10-00-00\btc_prices_e2e.json
INFO     btc_app.FileHandler:file_handler.py:103 Calculated max BTC price 76663.99 from 1 records
INFO     btc_app.main:main.py:163 Sending email report with graph=test_runs\2026-04-27_21-29-03\generated\tests_e2e_test_main_workflow.py_test_main_happy_path\test_runs\2026-04-22_10-00-00\btc_graph.png and json=test_runs\2026-04-27_21-29-03\generated\tests_e2e_test_main_workflow.py_test_main_happy_path\test_runs\2026-04-22_10-00-00\btc_prices_e2e.json
INFO     btc_app.EmailSender:email_sender.py:88 Preparing BTC report email for receiver@example.com with 2 attachment(s)
INFO     btc_app.EmailSender:email_sender.py:437 Opening SMTP connection to smtp.example.com:587 with timeout=30.0s for email report (attempt 1/3)
INFO     btc_app.EmailSender:email_sender.py:447 Starting TLS for email report
INFO     btc_app.EmailSender:email_sender.py:451 Authenticating SMTP session for email report
INFO     btc_app.EmailSender:email_sender.py:453 Sending SMTP message for email report
INFO     btc_app.EmailSender:email_sender.py:471 Sent email report to receiver@example.com
INFO     btc_app.main:main.py:206 Writing passed run summary for output test_runs\2026-04-27_21-29-03\generated\tests_e2e_test_main_workflow.py_test_main_happy_path\test_runs\2026-04-22_10-00-00\btc_prices_e2e.json
INFO     btc_app.main:main.py:220 Graph saved to test_runs\2026-04-27_21-29-03\generated\tests_e2e_test_main_workflow.py_test_main_happy_path\test_runs\2026-04-22_10-00-00\btc_graph.png
INFO     btc_app.main:main.py:221 Max price for run: 76663.995
INFO     btc_app.main:main.py:222 JSON saved to test_runs\2026-04-27_21-29-03\generated\tests_e2e_test_main_workflow.py_test_main_happy_path\test_runs\2026-04-22_10-00-00\btc_prices_e2e.json
INFO     btc_app.main:main.py:223 Run summary saved to test_runs\2026-04-27_21-29-03\generated\tests_e2e_test_main_workflow.py_test_main_happy_path\test_runs\2026-04-22_10-00-00\btc_prices_e2e_run_summary.json
```