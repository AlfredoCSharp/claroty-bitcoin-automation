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
INFO     btc_app.EmailSender:email_sender.py:74 Preparing BTC report email for receiver@example.com with attachment tests\_tmp\ea8f8f05-d80b-4358-8a24-be9912efb126\graph.png
INFO     btc_app.EmailSender:email_sender.py:74 Preparing BTC report email for receiver@example.com with attachment tests\_tmp\ea8f8f05-d80b-4358-8a24-be9912efb126\graph.png
INFO     btc_app.EmailSender:email_sender.py:405 Sent email report to receiver@example.com
INFO     btc_app.EmailSender:email_sender.py:405 Sent email report to receiver@example.com
```