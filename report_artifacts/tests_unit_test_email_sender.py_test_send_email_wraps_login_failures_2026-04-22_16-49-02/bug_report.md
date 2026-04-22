# Test Report: tests/unit/test_email_sender.py::test_send_email_wraps_login_failures

- Test Type: unit
- Outcome: passed

## Actions
Run isolated unit scenario for `tests/unit/test_email_sender.py::test_send_email_wraps_login_failures` with mocked or dummy dependencies.

## Expected Result
The unit under test should return the expected result or raise the expected exception, and all assertions should pass.

## Actual Result
PASS: The scenario passed and all assertions completed successfully.

## Application Logs
```text
INFO     btc_app.EmailSender:email_sender.py:60 Preparing BTC report email for receiver@example.com with attachment tests\_tmp\a1618e3c-6465-41e7-a6b2-6e03743ab28d\graph.png
ERROR    btc_app.EmailSender:email_sender.py:82 Failed to send BTC report email: bad credentials
```