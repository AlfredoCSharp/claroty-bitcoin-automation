# Test Report: tests/unit/test_email_sender.py::test_email_pytest_results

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
INFO     btc_app.EmailSender:email_sender.py:134 Preparing pytest results email for receiver@example.com with 2 attachment(s)
INFO     btc_app.EmailSender:email_sender.py:134 Preparing pytest results email for receiver@example.com with 2 attachment(s)
INFO     btc_app.EmailSender:email_sender.py:437 Opening SMTP connection to smtp.example.com:587 with timeout=30.0s for pytest results email (attempt 1/3)
INFO     btc_app.EmailSender:email_sender.py:437 Opening SMTP connection to smtp.example.com:587 with timeout=30.0s for pytest results email (attempt 1/3)
INFO     btc_app.EmailSender:email_sender.py:447 Starting TLS for pytest results email
INFO     btc_app.EmailSender:email_sender.py:447 Starting TLS for pytest results email
INFO     btc_app.EmailSender:email_sender.py:451 Authenticating SMTP session for pytest results email
INFO     btc_app.EmailSender:email_sender.py:451 Authenticating SMTP session for pytest results email
INFO     btc_app.EmailSender:email_sender.py:453 Sending SMTP message for pytest results email
INFO     btc_app.EmailSender:email_sender.py:453 Sending SMTP message for pytest results email
INFO     btc_app.EmailSender:email_sender.py:471 Sent pytest results email to receiver@example.com
INFO     btc_app.EmailSender:email_sender.py:471 Sent pytest results email to receiver@example.com
```