# Test Report: tests/unit/test_email_sender.py::test_email_sender_wraps_login_failures_as_delivery_errors

- Test Type: unit
- Outcome: passed

## Actions
Force the SMTP mock to fail during login while sending a valid report email.

## Expected Result
The sender should raise EmailDeliveryError so authentication failures are surfaced consistently.

## Actual Result
PASS: Verified expected result. The sender should raise EmailDeliveryError so authentication failures are surfaced consistently.

## Application Logs
```text
INFO     btc_app.EmailSender:email_sender.py:77 Preparing BTC report email for receiver@example.com with attachment tests\_tmp\6b868f69-c4a1-4cca-97aa-60e2026e4358\graph.png
INFO     btc_app.EmailSender:email_sender.py:77 Preparing BTC report email for receiver@example.com with attachment tests\_tmp\6b868f69-c4a1-4cca-97aa-60e2026e4358\graph.png
ERROR    btc_app.EmailSender:email_sender.py:109 Failed to send BTC report email: bad credentials
ERROR    btc_app.EmailSender:email_sender.py:109 Failed to send BTC report email: bad credentials
```