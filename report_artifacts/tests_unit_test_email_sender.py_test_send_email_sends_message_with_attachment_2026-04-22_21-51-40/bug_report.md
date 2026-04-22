# Test Report: tests/unit/test_email_sender.py::test_send_email_sends_message_with_attachment

- Test Type: unit
- Outcome: passed

## Actions
Run isolated unit scenario for `tests/unit/test_email_sender.py::test_send_email_sends_message_with_attachment` with mocked or dummy dependencies.

## Expected Result
The unit under test should return the expected result or raise the expected exception, and all assertions should pass.

## Actual Result
PASS: The scenario passed and all assertions completed successfully.

## Application Logs
```text
INFO     btc_app.EmailSender:email_sender.py:60 Preparing BTC report email for receiver@example.com with attachment tests\_tmp\2c6fee61-dbc3-4a5e-ad8b-6336178e280e\graph.png
INFO     btc_app.EmailSender:email_sender.py:85 Sent BTC report email to receiver@example.com
```