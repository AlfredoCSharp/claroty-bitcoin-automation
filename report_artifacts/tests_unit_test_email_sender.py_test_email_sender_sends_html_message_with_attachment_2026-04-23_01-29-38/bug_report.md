# Test Report: tests/unit/test_email_sender.py::test_email_sender_sends_html_message_with_attachment

- Test Type: unit
- Outcome: passed

## Actions
Send a report email through the SMTP mock using a generated PNG attachment and inspect the outbound message.

## Expected Result
The sender should start TLS, authenticate, send one message, attach the graph, and include the HTML checklist content in the email body.

## Actual Result
PASS: Verified expected result. The sender should start TLS, authenticate, send one message, attach the graph, and include the HTML checklist content in the email body.

## Application Logs
```text
INFO     btc_app.EmailSender:email_sender.py:77 Preparing BTC report email for receiver@example.com with 2 attachment(s)
INFO     btc_app.EmailSender:email_sender.py:77 Preparing BTC report email for receiver@example.com with 2 attachment(s)
INFO     btc_app.EmailSender:email_sender.py:409 Opening SMTP connection to smtp.example.com:587 with timeout=15s for email report
INFO     btc_app.EmailSender:email_sender.py:409 Opening SMTP connection to smtp.example.com:587 with timeout=15s for email report
INFO     btc_app.EmailSender:email_sender.py:417 Starting TLS for email report
INFO     btc_app.EmailSender:email_sender.py:417 Starting TLS for email report
INFO     btc_app.EmailSender:email_sender.py:419 Authenticating SMTP session for email report
INFO     btc_app.EmailSender:email_sender.py:419 Authenticating SMTP session for email report
INFO     btc_app.EmailSender:email_sender.py:421 Sending SMTP message for email report
INFO     btc_app.EmailSender:email_sender.py:421 Sending SMTP message for email report
INFO     btc_app.EmailSender:email_sender.py:427 Sent email report to receiver@example.com
INFO     btc_app.EmailSender:email_sender.py:427 Sent email report to receiver@example.com
```