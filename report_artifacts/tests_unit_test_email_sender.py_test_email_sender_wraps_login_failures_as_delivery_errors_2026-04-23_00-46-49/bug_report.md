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
INFO     btc_app.EmailSender:email_sender.py:74 Preparing BTC report email for receiver@example.com with attachment tests\_tmp\fe515492-7a51-495b-b2fd-269e8ddb3f67\graph.png
INFO     btc_app.EmailSender:email_sender.py:74 Preparing BTC report email for receiver@example.com with attachment tests\_tmp\fe515492-7a51-495b-b2fd-269e8ddb3f67\graph.png
ERROR    btc_app.EmailSender:email_sender.py:402 Failed to send email report: bad credentials
ERROR    btc_app.EmailSender:email_sender.py:402 Failed to send email report: bad credentials
```