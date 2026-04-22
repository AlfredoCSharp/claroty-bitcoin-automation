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
INFO     btc_app.main:main.py:124 Starting BTC collection run
INFO     btc_app.BTCService:bitcoin_service.py:41 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3)
INFO     btc_app.BTCClient:bitcoin_client.py:140 Received BTC API response successfully with status 200 in 0.404 seconds
INFO     btc_app.BTCService:bitcoin_service.py:49 Created BTC record: {'timestamp': '2026-04-23T00:46:53+03:00', 'price_usd': 78814.445}
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: tests\_tmp\862225bc-ec83-49b9-a080-f38f07dc28a9\btc_prices_e2e.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 1 BTC records to tests\_tmp\862225bc-ec83-49b9-a080-f38f07dc28a9\btc_prices_e2e.json
INFO     btc_app.BTCService:bitcoin_service.py:68 Persisted BTC record to tests\_tmp\862225bc-ec83-49b9-a080-f38f07dc28a9\btc_prices_e2e.json
INFO     btc_app.main:main.py:89 Collected BTC record: {'timestamp': '2026-04-23T00:46:53+03:00', 'price_usd': 78814.445}
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\862225bc-ec83-49b9-a080-f38f07dc28a9\btc_prices_e2e.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from tests\_tmp\862225bc-ec83-49b9-a080-f38f07dc28a9\btc_prices_e2e.json
INFO     btc_app.GraphGenerator:graph_generator.py:129 Wrote graph metadata to tests\_tmp\862225bc-ec83-49b9-a080-f38f07dc28a9\btc_graph_e2e.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:102 Generated BTC graph with 1 points at tests\_tmp\862225bc-ec83-49b9-a080-f38f07dc28a9\btc_graph_e2e.png
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from tests\_tmp\862225bc-ec83-49b9-a080-f38f07dc28a9\btc_prices_e2e.json
INFO     btc_app.FileHandler:file_handler.py:103 Calculated max BTC price 78814.45 from 1 records
INFO     btc_app.EmailSender:email_sender.py:74 Preparing BTC report email for receiver@example.com with attachment tests\_tmp\862225bc-ec83-49b9-a080-f38f07dc28a9\btc_graph_e2e.png
INFO     btc_app.EmailSender:email_sender.py:405 Sent email report to receiver@example.com
INFO     btc_app.main:main.py:201 Graph saved to tests\_tmp\862225bc-ec83-49b9-a080-f38f07dc28a9\btc_graph_e2e.png
INFO     btc_app.main:main.py:202 Max price for run: 78814.445
INFO     btc_app.main:main.py:203 JSON saved to tests\_tmp\862225bc-ec83-49b9-a080-f38f07dc28a9\btc_prices_e2e.json
INFO     btc_app.main:main.py:204 Run summary saved to tests\_tmp\862225bc-ec83-49b9-a080-f38f07dc28a9\btc_prices_e2e_run_summary.json
```