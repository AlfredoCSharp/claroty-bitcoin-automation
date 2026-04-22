# Test Report: tests/unit/test_bitcoin_service.py::test_service_save_record_appends_a_new_domain_record_to_existing_history

- Test Type: unit
- Outcome: failed

## Actions
Load one existing BTCPriceRecord from the file handler mock and save a second valid BTCPriceRecord through BTCService.save_record().

## Expected Result
The service should persist both records in order and call save_records() exactly once.

## Actual Result
FAIL: Service appends a newly collected record to existing stored data did not meet the expected result. Review the traceback and expanded application logs for the exact cause.

## Application Logs
```text
INFO     btc_app.BTCService:bitcoin_service.py:68 Persisted BTC record to <Mock name='mock.output_path' id='1985313047280'>
INFO     btc_app.BTCService:bitcoin_service.py:68 Persisted BTC record to <Mock name='mock.output_path' id='1985313047280'>
```

## Failure Details
```text
@pytest.mark.testcase(
        title="Service appends a newly collected record to existing stored data",
        action="Load one existing BTCPriceRecord from the file handler mock and save a second valid BTCPriceRecord through BTCService.save_record().",
        expected_result="The service should persist both records in order and call save_records() exactly once.",
    )
    def test_service_save_record_appends_a_new_domain_record_to_existing_history() -> None:
        existing_record = BTCPriceRecord(
            timestamp=datetime(2026, 4, 19, 10, 0, 0, tzinfo=timezone.utc),
            price_usd=50000.0,
        )
        new_record = BTCPriceRecord(
            timestamp=datetime(2026, 4, 19, 10, 1, 0, tzinfo=timezone.utc),
            price_usd=51000.0,
        )
        file_handler = Mock()
        file_handler.load_records.return_value = [existing_record]
    
        service = BTCService(client=Mock(), file_handler=file_handler)
        service.save_record(new_record)
    
>       file_handler.save_records.assert_called_once()

tests\unit\test_bitcoin_service.py:79: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <Mock name='mock.save_records' id='1985313047616'>

    def assert_called_once(self):
        """assert that the mock was called only once.
        """
        if not self.call_count == 1:
            msg = ("Expected '%s' to have been called once. Called %s times.%s"
                   % (self._mock_name or 'mock',
                      self.call_count,
                      self._calls_repr()))
>           raise AssertionError(msg)
E           AssertionError: Expected 'save_records' to have been called once. Called 0 times.

C:\Python313\Lib\unittest\mock.py:956: AssertionError
```