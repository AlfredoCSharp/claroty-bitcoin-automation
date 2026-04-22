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
INFO     btc_app.main:main.py:77 Starting BTC collection run
INFO     btc_app.BTCService:bitcoin_service.py:41 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/3)
INFO     btc_app.BTCClient:bitcoin_client.py:140 Received BTC API response successfully with status 200 in 0.241 seconds
INFO     btc_app.BTCService:bitcoin_service.py:49 Created BTC record: {'timestamp': '2026-04-22T23:37:05+03:00', 'price_usd': 78574.045}
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: tests\_tmp\f715ff4b-0862-44ea-b6f3-e279ee7aace1\btc_prices_e2e.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 1 BTC records to tests\_tmp\f715ff4b-0862-44ea-b6f3-e279ee7aace1\btc_prices_e2e.json
INFO     btc_app.BTCService:bitcoin_service.py:65 Persisted BTC record to tests\_tmp\f715ff4b-0862-44ea-b6f3-e279ee7aace1\btc_prices_e2e.json
INFO     btc_app.main:main.py:52 Collected BTC record: {'timestamp': '2026-04-22T23:37:05+03:00', 'price_usd': 78574.045}
INFO     btc_app.GraphGenerator:graph_generator.py:37 Starting graph generation from tests\_tmp\f715ff4b-0862-44ea-b6f3-e279ee7aace1\btc_prices_e2e.json
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from tests\_tmp\f715ff4b-0862-44ea-b6f3-e279ee7aace1\btc_prices_e2e.json
INFO     btc_app.GraphGenerator:graph_generator.py:129 Wrote graph metadata to tests\_tmp\f715ff4b-0862-44ea-b6f3-e279ee7aace1\btc_graph_e2e.meta.json
INFO     btc_app.GraphGenerator:graph_generator.py:102 Generated BTC graph with 1 points at tests\_tmp\f715ff4b-0862-44ea-b6f3-e279ee7aace1\btc_graph_e2e.png
INFO     btc_app.FileHandler:file_handler.py:60 Loaded 1 BTC records from tests\_tmp\f715ff4b-0862-44ea-b6f3-e279ee7aace1\btc_prices_e2e.json
INFO     btc_app.FileHandler:file_handler.py:86 Calculated max BTC price 78574.04 from 1 records
INFO     btc_app.EmailSender:email_sender.py:77 Preparing BTC report email for receiver@example.com with attachment tests\_tmp\f715ff4b-0862-44ea-b6f3-e279ee7aace1\btc_graph_e2e.png
INFO     btc_app.EmailSender:email_sender.py:112 Sent BTC report email to receiver@example.com
INFO     btc_app.main:main.py:154 Graph saved to tests\_tmp\f715ff4b-0862-44ea-b6f3-e279ee7aace1\btc_graph_e2e.png
INFO     btc_app.main:main.py:155 Max price for run: 78574.045
INFO     btc_app.main:main.py:156 JSON saved to tests\_tmp\f715ff4b-0862-44ea-b6f3-e279ee7aace1\btc_prices_e2e.json
INFO     btc_app.main:main.py:157 Run summary saved to tests\_tmp\f715ff4b-0862-44ea-b6f3-e279ee7aace1\btc_prices_e2e_run_summary.json
```