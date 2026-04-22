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
INFO     btc_app.EmailSender:email_sender.py:77 Preparing BTC report email for receiver@example.com with attachment tests\_tmp\bae1f3eb-cab3-41f8-8c21-5a74e827e6c0\graph.png
INFO     btc_app.EmailSender:email_sender.py:77 Preparing BTC report email for receiver@example.com with attachment tests\_tmp\bae1f3eb-cab3-41f8-8c21-5a74e827e6c0\graph.png
INFO     btc_app.EmailSender:email_sender.py:112 Sent BTC report email to receiver@example.com
INFO     btc_app.EmailSender:email_sender.py:112 Sent BTC report email to receiver@example.com
```