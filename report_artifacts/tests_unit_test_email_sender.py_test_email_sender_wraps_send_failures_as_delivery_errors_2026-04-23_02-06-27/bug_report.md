# Test Report: tests/unit/test_email_sender.py::test_email_sender_wraps_send_failures_as_delivery_errors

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
INFO     btc_app.EmailSender:email_sender.py:77 Preparing BTC report email for receiver@example.com with 1 attachment(s)
INFO     btc_app.EmailSender:email_sender.py:77 Preparing BTC report email for receiver@example.com with 1 attachment(s)
INFO     btc_app.EmailSender:email_sender.py:409 Opening SMTP connection to smtp.example.com:587 with timeout=15s for email report
INFO     btc_app.EmailSender:email_sender.py:409 Opening SMTP connection to smtp.example.com:587 with timeout=15s for email report
INFO     btc_app.EmailSender:email_sender.py:417 Starting TLS for email report
INFO     btc_app.EmailSender:email_sender.py:417 Starting TLS for email report
INFO     btc_app.EmailSender:email_sender.py:419 Authenticating SMTP session for email report
INFO     btc_app.EmailSender:email_sender.py:419 Authenticating SMTP session for email report
INFO     btc_app.EmailSender:email_sender.py:421 Sending SMTP message for email report
INFO     btc_app.EmailSender:email_sender.py:421 Sending SMTP message for email report
ERROR    btc_app.EmailSender:email_sender.py:424 Failed to send email report: smtp down
ERROR    btc_app.EmailSender:email_sender.py:424 Failed to send email report: smtp down
```