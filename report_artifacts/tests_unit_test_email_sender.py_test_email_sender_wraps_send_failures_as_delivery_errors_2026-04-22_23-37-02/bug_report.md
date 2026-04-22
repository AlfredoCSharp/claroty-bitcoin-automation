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
INFO     btc_app.EmailSender:email_sender.py:77 Preparing BTC report email for receiver@example.com with attachment tests\_tmp\6902ad46-28ea-4618-81eb-0df8a486555b\graph.png
INFO     btc_app.EmailSender:email_sender.py:77 Preparing BTC report email for receiver@example.com with attachment tests\_tmp\6902ad46-28ea-4618-81eb-0df8a486555b\graph.png
ERROR    btc_app.EmailSender:email_sender.py:109 Failed to send BTC report email: smtp down
ERROR    btc_app.EmailSender:email_sender.py:109 Failed to send BTC report email: smtp down
```