# Test Report: tests/integration/test_service_file_handler_integration.py::test_service_persists_multiple_live_records_with_the_real_file_handler

- Test Type: integration
- Outcome: failed

## Actions
Collect two live BTC records at different timestamps and save them through the real FileHandler implementation.

## Expected Result
The persisted JSON should load back as two BTCPriceRecord objects with positive prices.

## Actual Result
FAIL: Service persists multiple live records through the real file handler did not meet the expected result. Review the traceback and expanded application logs for the exact cause.

## Application Logs
```text
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.381 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.381 seconds
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-22T10:00:00+00:00', 'scheduled_at': '2026-04-22T10:00:00+00:00', 'collected_at': '2026-04-22T10:01:00+00:00', 'price_usd': 78332.645}
INFO     btc_app.BTCService:bitcoin_service.py:60 Created BTC record: {'timestamp': '2026-04-22T10:00:00+00:00', 'scheduled_at': '2026-04-22T10:00:00+00:00', 'collected_at': '2026-04-22T10:01:00+00:00', 'price_usd': 78332.645}
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\9623a766-8647-4185-8b25-86945b989de3\btc_prices.json
INFO     btc_app.BTCService:bitcoin_service.py:70 Saving BTC record to tests\_tmp\9623a766-8647-4185-8b25-86945b989de3\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: tests\_tmp\9623a766-8647-4185-8b25-86945b989de3\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:37 Output file does not exist yet: tests\_tmp\9623a766-8647-4185-8b25-86945b989de3\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 1 BTC records to tests\_tmp\9623a766-8647-4185-8b25-86945b989de3\btc_prices.json
INFO     btc_app.FileHandler:file_handler.py:76 Saved 1 BTC records to tests\_tmp\9623a766-8647-4185-8b25-86945b989de3\btc_prices.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\9623a766-8647-4185-8b25-86945b989de3\btc_prices.json
INFO     btc_app.BTCService:bitcoin_service.py:83 Persisted BTC record to tests\_tmp\9623a766-8647-4185-8b25-86945b989de3\btc_prices.json
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCService:bitcoin_service.py:46 Collecting a single BTC price record
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:78 Requesting BTC spot price payload from https://api.coinbase.com/v2/prices/BTC-USD/spot (attempt 1/2, timeout=10s)
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.371 seconds
INFO     btc_app.BTCClient:bitcoin_client.py:141 Received BTC API response successfully with status 200 in 0.371 seconds
```

## Failure Details
```text
temp_dir = WindowsPath('tests/_tmp/9623a766-8647-4185-8b25-86945b989de3')
live_btc_payload = {'data': {'amount': '78318.055', 'base': 'BTC', 'currency': 'USD'}}

    @pytest.mark.live_api
    @pytest.mark.timeout(20)
    @pytest.mark.testcase(
        title="Service persists multiple live records through the real file handler",
        action="Collect two live BTC records at different timestamps and save them through the real FileHandler implementation.",
        expected_result="The persisted JSON should load back as two BTCPriceRecord objects with positive prices.",
    )
    def test_service_persists_multiple_live_records_with_the_real_file_handler(temp_dir, live_btc_payload) -> None:
        file_handler = FileHandler(output_file=temp_dir / "btc_prices.json")
        now_values = iter([
            datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
            datetime(2026, 4, 22, 10, 1, 0, tzinfo=timezone.utc),
        ])
        service = BTCService(
            client=BTCClient(max_retries=2, retry_delay_seconds=1),
            file_handler=file_handler,
            now_provider=lambda: next(now_values),
        )
    
        first_record = service.collect_single_record()
        service.save_record(first_record)
>       second_record = service.collect_single_record()
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

tests\integration\test_service_file_handler_integration.py:33: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
bl\bitcoin_service.py:50: in collect_single_record
    effective_scheduled_at = scheduled_at or self.now_provider()
                                             ^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

>       now_provider=lambda: next(now_values),
                             ^^^^^^^^^^^^^^^^
    )
E   StopIteration

tests\integration\test_service_file_handler_integration.py:28: StopIteration
```