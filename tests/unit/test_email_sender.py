from __future__ import annotations

from unittest.mock import MagicMock, Mock

import pytest

from utils.email_sender import EmailConfigurationError, EmailDeliveryError, EmailSender


@pytest.mark.testcase(
    title="Email sender delivers an HTML report with the graph attached",
    action="Send a report email through the SMTP mock using a generated PNG attachment and inspect the outbound message.",
    expected_result="The sender should start TLS, authenticate, send one message, attach the graph, and include the HTML checklist content in the email body.",
)
def test_email_sender_sends_html_message_with_attachment(temp_dir) -> None:
    attachment = temp_dir / "graph.png"
    attachment.write_bytes(b"fake-png")
    smtp_instance = MagicMock()
    smtp_factory = Mock(return_value=smtp_instance)

    sender = EmailSender(
        sender="sender@example.com",
        password="secret",
        receiver="receiver@example.com",
        smtp_server="smtp.example.com",
        smtp_port=587,
        smtp_factory=smtp_factory,
    )

    sender.send_email(
        subject="BTC Price Report",
        body="Maximum BTC price in the last run: 50000.0 USD",
        attachment_path=attachment,
    )

    smtp_factory.assert_called_once_with("smtp.example.com", 587)
    smtp_instance.__enter__().starttls.assert_called_once()
    smtp_instance.__enter__().login.assert_called_once_with("sender@example.com", "secret")
    smtp_instance.__enter__().send_message.assert_called_once()
    sent_message = smtp_instance.__enter__().send_message.call_args.args[0]
    html_part = sent_message.get_body(preferencelist=("html",))
    assert html_part is not None
    html_body = html_part.get_content()
    assert "Home Assignment Submission Checklist" in html_body
    assert "Archive the Python code and automated tests into a ZIP file." in html_body


@pytest.mark.testcase(
    title="Email sender fails fast when configuration is missing",
    action="Clear the required environment variables and call EmailSender.send_email() without any explicit SMTP configuration.",
    expected_result="The sender should raise EmailConfigurationError listing that required email configuration is missing.",
)
def test_email_sender_raises_configuration_error_when_required_settings_are_missing(monkeypatch: pytest.MonkeyPatch) -> None:
    for key in ("EMAIL_SENDER", "EMAIL_PASSWORD", "EMAIL_RECEIVER", "SMTP_SERVER", "SMTP_PORT"):
        monkeypatch.delenv(key, raising=False)

    sender = EmailSender(
        sender=None,
        password=None,
        receiver=None,
        smtp_server=None,
        smtp_port=None,
    )

    with pytest.raises(EmailConfigurationError, match="Missing required email configuration"):
        sender.send_email("subject", "body", tmp_path := "graph.png")


@pytest.mark.testcase(
    title="Email sender rejects missing attachment files",
    action="Call EmailSender.send_email() with an attachment path that does not exist on disk.",
    expected_result="The sender should raise FileNotFoundError before attempting any SMTP interaction.",
)
def test_email_sender_raises_file_not_found_when_attachment_is_missing() -> None:
    sender = EmailSender(
        sender="sender@example.com",
        password="secret",
        receiver="receiver@example.com",
        smtp_server="smtp.example.com",
        smtp_port=587,
    )

    with pytest.raises(FileNotFoundError, match="Attachment file does not exist"):
        sender.send_email("subject", "body", "missing.png")


@pytest.mark.testcase(
    title="Email sender rejects empty message subjects",
    action="Call EmailSender.send_email() with an empty subject string and a valid attachment path.",
    expected_result="The sender should raise ValueError indicating that the subject must not be empty.",
)
def test_email_sender_rejects_empty_subject_lines(temp_dir) -> None:
    attachment = temp_dir / "graph.png"
    attachment.write_bytes(b"fake-png")
    sender = EmailSender(
        sender="sender@example.com",
        password="secret",
        receiver="receiver@example.com",
        smtp_server="smtp.example.com",
        smtp_port=587,
    )

    with pytest.raises(ValueError, match="subject must not be empty"):
        sender.send_email("", "body", attachment)


@pytest.mark.testcase(
    title="Email sender wraps SMTP login failures in a delivery error",
    action="Force the SMTP mock to fail during login while sending a valid report email.",
    expected_result="The sender should raise EmailDeliveryError so authentication failures are surfaced consistently.",
)
def test_email_sender_wraps_login_failures_as_delivery_errors(temp_dir) -> None:
    attachment = temp_dir / "graph.png"
    attachment.write_bytes(b"fake-png")
    smtp_instance = MagicMock()
    smtp_instance.__enter__().login.side_effect = OSError("bad credentials")
    smtp_factory = Mock(return_value=smtp_instance)

    sender = EmailSender(
        sender="sender@example.com",
        password="secret",
        receiver="receiver@example.com",
        smtp_server="smtp.example.com",
        smtp_port=587,
        smtp_factory=smtp_factory,
    )

    with pytest.raises(EmailDeliveryError, match="Failed to send email report"):
        sender.send_email("subject", "body", attachment)


@pytest.mark.testcase(
    title="Email sender wraps SMTP send failures in a delivery error",
    action="Force the SMTP mock to fail when sending the prepared email message.",
    expected_result="The sender should raise EmailDeliveryError so transport failures are surfaced consistently.",
)
def test_email_sender_wraps_send_failures_as_delivery_errors(temp_dir) -> None:
    attachment = temp_dir / "graph.png"
    attachment.write_bytes(b"fake-png")
    smtp_instance = MagicMock()
    smtp_instance.__enter__().send_message.side_effect = OSError("smtp down")
    smtp_factory = Mock(return_value=smtp_instance)

    sender = EmailSender(
        sender="sender@example.com",
        password="secret",
        receiver="receiver@example.com",
        smtp_server="smtp.example.com",
        smtp_port=587,
        smtp_factory=smtp_factory,
    )

    with pytest.raises(EmailDeliveryError, match="Failed to send email report"):
        sender.send_email("subject", "body", attachment)
