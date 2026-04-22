# Test Report: tests/test_service_unit.py::test_service_save_record_delegates_to_persistence

- Test Type: unit
- Outcome: failed

## Actions
Run isolated unit scenario for `tests/test_service_unit.py::test_service_save_record_delegates_to_persistence` with mocked or dummy dependencies.

## Expected Result
The unit under test should return the expected result or raise the expected exception, and all assertions should pass.

## Actual Result
FAIL: Service save record delegates to persistence did not meet the expected result. Review the traceback and expanded application logs for the exact cause.

## Application Logs
```text
INFO     btc_app.BTCService:bitcoin_service.py:59 Saving BTC record to <Mock name='mock.output_path' id='2826006293408'>
INFO     btc_app.BTCService:bitcoin_service.py:59 Saving BTC record to <Mock name='mock.output_path' id='2826006293408'>
INFO     btc_app.BTCService:bitcoin_service.py:70 Persisted BTC record to <Mock name='mock.output_path' id='2826006293408'>
INFO     btc_app.BTCService:bitcoin_service.py:70 Persisted BTC record to <Mock name='mock.output_path' id='2826006293408'>
```

## Failure Details
```text
sample_btc_record = BTCPriceRecord(timestamp=datetime.datetime(2026, 4, 22, 10, 0, tzinfo=datetime.timezone.utc), price_usd=50000.12)

    @pytest.mark.unit
    def test_service_save_record_delegates_to_persistence(sample_btc_record) -> None:
        file_handler = Mock()
        file_handler.append_record = Mock()
        service = BTCService(client=Mock(), file_handler=file_handler)
    
        service.save_record(sample_btc_record)
    
>       file_handler.append_record.assert_called_once_with(sample_btc_record)

tests\test_service_unit.py:45: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <Mock name='mock.append_record' id='2826006292736'>
args = (BTCPriceRecord(timestamp=datetime.datetime(2026, 4, 22, 10, 0, tzinfo=datetime.timezone.utc), price_usd=50000.12),)
kwargs = {}, msg = "Expected 'append_record' to be called once. Called 0 times."

    def assert_called_once_with(self, /, *args, **kwargs):
        """assert that the mock was called exactly once and that that call was
        with the specified arguments."""
        if not self.call_count == 1:
            msg = ("Expected '%s' to be called once. Called %s times.%s"
                   % (self._mock_name or 'mock',
                      self.call_count,
                      self._calls_repr()))
>           raise AssertionError(msg)
E           AssertionError: Expected 'append_record' to be called once. Called 0 times.

C:\Python313\Lib\unittest\mock.py:988: AssertionError
```