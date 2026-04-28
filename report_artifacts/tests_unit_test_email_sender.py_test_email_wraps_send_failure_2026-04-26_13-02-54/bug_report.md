# Test Report: tests/unit/test_email_sender.py::test_email_wraps_send_failure

- Test Type: unit
- Outcome: passed

## Actions
Force the SMTP mock to fail when sending the prepared email message.

## Expected Result
The sender should raise EmailDeliveryError so transport failures are surfaced consistently.

## Actual Result
PASS: Verified expected result. The sender should raise EmailDeliveryError so transport failures are surfaced consistently.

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
ERROR    btc_app.EmailSender:email_sender.py:468 Failed to send email report: smtp down
ERROR    btc_app.EmailSender:email_sender.py:468 Failed to send email report: smtp down
```