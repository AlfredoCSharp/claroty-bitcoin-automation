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
INFO     btc_app.EmailSender:email_sender.py:74 Preparing BTC report email for receiver@example.com with attachment tests\_tmp\2b897de4-fbe7-4e80-b283-bbb5911afe22\graph.png
INFO     btc_app.EmailSender:email_sender.py:74 Preparing BTC report email for receiver@example.com with attachment tests\_tmp\2b897de4-fbe7-4e80-b283-bbb5911afe22\graph.png
ERROR    btc_app.EmailSender:email_sender.py:402 Failed to send email report: smtp down
ERROR    btc_app.EmailSender:email_sender.py:402 Failed to send email report: smtp down
```