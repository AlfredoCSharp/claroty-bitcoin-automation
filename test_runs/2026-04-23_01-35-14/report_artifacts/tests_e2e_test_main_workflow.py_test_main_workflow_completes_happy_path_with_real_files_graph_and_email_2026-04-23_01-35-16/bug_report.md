# Test Report: tests/e2e/test_main_workflow.py::test_main_workflow_completes_happy_path_with_real_files_graph_and_email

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
INFO     btc_app.main:main.py:130 Starting BTC collection run
INFO     btc_app.main:main.py:84 Starting collection loop for 60.00 seconds with interval 0.00 seconds
INFO     btc_app.BTCService:bitcoin_service.py:41 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.310 seconds
INFO     btc_app.BTCService:bitcoin_service.py:49 Created BTC record: {'timestamp': '2026-04-23T01:35:16+03:00', 'price_usd': 78515.955}
INFO     btc_app.BTCService:bitcoin_service.py:59 Saving BTC record to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_main_workflow_completes_happy_path_with_real_files_graph_and_email\btc_prices_e2e.json
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_main_workflow_completes_happy_path_with_real_files_graph_and_email\btc_prices_e2e.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 1 BTC records to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_main_workflow_completes_happy_path_with_real_files_graph_and_email\btc_prices_e2e.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Persisted BTC record to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_main_workflow_completes_happy_path_with_real_files_graph_and_email\btc_prices_e2e.json
INFO     btc_app.main:main.py:94 Collected BTC record: {'timestamp': '2026-04-23T01:35:16+03:00', 'price_usd': 78515.955}
INFO     btc_app.main:main.py:99 Completed collection loop with 1 record(s)
INFO     btc_app.main:main.py:149 Generating graph from E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_main_workflow_completes_happy_path_with_real_files_graph_and_email\btc_prices_e2e.json
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_main_workflow_completes_happy_path_with_real_files_graph_and_email\btc_prices_e2e.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_main_workflow_completes_happy_path_with_real_files_graph_and_email\btc_prices_e2e.json
INFO     btc_app.GraphGenerator:graph_generator.py:94 Saving BTC graph to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_main_workflow_completes_happy_path_with_real_files_graph_and_email\btc_graph_e2e.png
INFO     btc_app.GraphGenerator:graph_generator.py:126 Saving graph metadata to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_main_workflow_completes_happy_path_with_real_files_graph_and_email\btc_graph_e2e.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:131 Wrote graph metadata to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_main_workflow_completes_happy_path_with_real_files_graph_and_email\btc_graph_e2e.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:103 Generated BTC graph with 1 points at E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_main_workflow_completes_happy_path_with_real_files_graph_and_email\btc_graph_e2e.png
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_main_workflow_completes_happy_path_with_real_files_graph_and_email\btc_prices_e2e.json
INFO     btc_app.FileHandler:file_handler.py:103 Calculated max BTC price 78515.96 from 1 records
INFO     btc_app.main:main.py:154 Sending email report with graph=E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_main_workflow_completes_happy_path_with_real_files_graph_and_email\btc_graph_e2e.png and json=E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_main_workflow_completes_happy_path_with_real_files_graph_and_email\btc_prices_e2e.json
INFO     btc_app.EmailSender:email_sender.py:77 Preparing BTC report email for receiver@example.com with 2 attachment(s)
INFO     btc_app.EmailSender:email_sender.py:409 Opening SMTP connection to smtp.example.com:587 with timeout=15s for email report
INFO     btc_app.EmailSender:email_sender.py:417 Starting TLS for email report
INFO     btc_app.EmailSender:email_sender.py:419 Authenticating SMTP session for email report
INFO     btc_app.EmailSender:email_sender.py:421 Sending SMTP message for email report
INFO     btc_app.EmailSender:email_sender.py:427 Sent email report to receiver@example.com
INFO     btc_app.main:main.py:197 Writing passed run summary for output E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_main_workflow_completes_happy_path_with_real_files_graph_and_email\btc_prices_e2e.json
INFO     btc_app.main:main.py:211 Graph saved to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_main_workflow_completes_happy_path_with_real_files_graph_and_email\btc_graph_e2e.png
INFO     btc_app.main:main.py:212 Max price for run: 78515.955
INFO     btc_app.main:main.py:213 JSON saved to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_main_workflow_completes_happy_path_with_real_files_graph_and_email\btc_prices_e2e.json
INFO     btc_app.main:main.py:214 Run summary saved to E:\claroty-bitcoin-automation\test_runs\2026-04-23_01-35-14\generated\tests_e2e_test_main_workflow.py_test_main_workflow_completes_happy_path_with_real_files_graph_and_email\btc_prices_e2e_run_summary.json
```