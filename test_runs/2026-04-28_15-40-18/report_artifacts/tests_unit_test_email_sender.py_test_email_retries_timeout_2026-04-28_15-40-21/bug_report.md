# Test Report: tests/unit/test_email_sender.py::test_email_retries_timeout

- Test Type: unit
- Outcome: passed

## Actions
Force the first SMTP attempt to fail with a timeout-like disconnect and let the second attempt succeed.

## Expected Result
The sender should retry once, then deliver the message successfully without raising an error.

## Actual Result
PASS: Verified expected result. The sender should retry once, then deliver the message successfully without raising an error.

## Application Logs
```text
INFO     btc_app.EmailSender:email_sender.py:88 Preparing BTC report email for receiver@example.com with 1 attachment(s)
INFO     btc_app.EmailSender:email_sender.py:88 Preparing BTC report email for receiver@example.com with 1 attachment(s)
INFO     btc_app.EmailSender:email_sender.py:437 Opening SMTP connection to smtp.example.com:587 with timeout=30.0s for email report (attempt 1/3)
INFO     btc_app.EmailSender:email_sender.py:437 Opening SMTP connection to smtp.example.com:587 with timeout=30.0s for email report (attempt 1/3)
INFO     btc_app.EmailSender:email_sender.py:447 Starting TLS for email report
INFO     btc_app.EmailSender:email_sender.py:447 Starting TLS for email report
INFO     btc_app.EmailSender:email_sender.py:451 Authenticating SMTP session for email report
INFO     btc_app.EmailSender:email_sender.py:451 Authenticating SMTP session for email report
INFO     btc_app.EmailSender:email_sender.py:453 Sending SMTP message for email report
INFO     btc_app.EmailSender:email_sender.py:453 Sending SMTP message for email report
WARNING  btc_app.EmailSender:email_sender.py:458 Transient SMTP failure while sending email report on attempt 1/3: Connection unexpectedly closed: The read operation timed out
WARNING  btc_app.EmailSender:email_sender.py:458 Transient SMTP failure while sending email report on attempt 1/3: Connection unexpectedly closed: The read operation timed out
INFO     btc_app.EmailSender:email_sender.py:437 Opening SMTP connection to smtp.example.com:587 with timeout=30.0s for email report (attempt 2/3)
INFO     btc_app.EmailSender:email_sender.py:437 Opening SMTP connection to smtp.example.com:587 with timeout=30.0s for email report (attempt 2/3)
INFO     btc_app.EmailSender:email_sender.py:447 Starting TLS for email report
INFO     btc_app.EmailSender:email_sender.py:447 Starting TLS for email report
INFO     btc_app.EmailSender:email_sender.py:451 Authenticating SMTP session for email report
INFO     btc_app.EmailSender:email_sender.py:451 Authenticating SMTP session for email report
INFO     btc_app.EmailSender:email_sender.py:453 Sending SMTP message for email report
INFO     btc_app.EmailSender:email_sender.py:453 Sending SMTP message for email report
INFO     btc_app.EmailSender:email_sender.py:471 Sent email report to receiver@example.com
INFO     btc_app.EmailSender:email_sender.py:471 Sent email report to receiver@example.com
```