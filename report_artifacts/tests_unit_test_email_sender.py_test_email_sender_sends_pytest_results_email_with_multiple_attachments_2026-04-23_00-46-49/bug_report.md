# Test Report: tests/unit/test_email_sender.py::test_email_sender_sends_pytest_results_email_with_multiple_attachments

- Test Type: unit
- Outcome: passed

## Actions
Send a pytest-results email through the SMTP mock with JSON and HTML result artifacts attached.

## Expected Result
The sender should attach all supplied artifacts, include the pytest summary HTML body, and send one message successfully.

## Actual Result
PASS: Verified expected result. The sender should attach all supplied artifacts, include the pytest summary HTML body, and send one message successfully.

## Application Logs
```text
INFO     btc_app.EmailSender:email_sender.py:111 Preparing pytest results email for receiver@example.com with 1 attachment(s)
INFO     btc_app.EmailSender:email_sender.py:111 Preparing pytest results email for receiver@example.com with 1 attachment(s)
INFO     btc_app.EmailSender:email_sender.py:405 Sent pytest results email to receiver@example.com
INFO     btc_app.EmailSender:email_sender.py:405 Sent pytest results email to receiver@example.com
```