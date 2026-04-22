# Test Report: tests/unit/test_email_sender.py::test_email_sender_raises_configuration_error_when_required_settings_are_missing

- Test Type: unit
- Outcome: passed

## Actions
Clear the required environment variables and call EmailSender.send_email() without any explicit SMTP configuration.

## Expected Result
The sender should raise EmailConfigurationError listing that required email configuration is missing.

## Actual Result
PASS: Verified expected result. The sender should raise EmailConfigurationError listing that required email configuration is missing.

## Application Logs
```text
No application logs were emitted during this test.
```