from __future__ import annotations

from unittest.mock import MagicMock, Mock

import pytest

from utils.email_sender import EmailConfigurationError, EmailDeliveryError, EmailSender


def test_send_email_sends_message_with_attachment(temp_dir) -> None:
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


def test_send_email_raises_when_configuration_is_missing(monkeypatch: pytest.MonkeyPatch) -> None:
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


def test_send_email_raises_when_attachment_is_missing() -> None:
    sender = EmailSender(
        sender="sender@example.com",
        password="secret",
        receiver="receiver@example.com",
        smtp_server="smtp.example.com",
        smtp_port=587,
    )

    with pytest.raises(FileNotFoundError, match="Attachment file does not exist"):
        sender.send_email("subject", "body", "missing.png")


def test_send_email_raises_when_subject_is_empty(temp_dir) -> None:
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


def test_send_email_wraps_login_failures(temp_dir) -> None:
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


def test_send_email_wraps_smtp_failures(temp_dir) -> None:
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
