# Test Report: tests/unit/test_email_sender.py::test_email_sender_raises_file_not_found_when_attachment_is_missing

- Test Type: unit
- Outcome: passed

## Actions
Call EmailSender.send_email() with an attachment path that does not exist on disk.

## Expected Result
The sender should raise FileNotFoundError before attempting any SMTP interaction.

## Actual Result
PASS: Verified expected result. The sender should raise FileNotFoundError before attempting any SMTP interaction.

## Application Logs
```text
No application logs were emitted during this test.
```