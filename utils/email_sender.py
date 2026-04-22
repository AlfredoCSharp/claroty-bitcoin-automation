from __future__ import annotations

import logging
import os
import smtplib
from email.message import EmailMessage
from pathlib import Path
from typing import Callable

from dotenv import load_dotenv

from utils.logger import get_logger

load_dotenv()


class EmailConfigurationError(ValueError):
    """Raised when email settings are missing or invalid."""


class EmailDeliveryError(RuntimeError):
    """Raised when the email report could not be delivered."""


class EmailSender:
    """Sends the final report email with the generated graph attached."""

    def __init__(
        self,
        *,
        sender: str | None = None,
        password: str | None = None,
        receiver: str | None = None,
        smtp_server: str | None = None,
        smtp_port: int | str | None = None,
        smtp_factory: Callable[..., smtplib.SMTP] = smtplib.SMTP,
        logger: logging.Logger | None = None,
    ) -> None:
        self.sender = sender or os.getenv("EMAIL_SENDER")
        self.password = password or os.getenv("EMAIL_PASSWORD")
        self.receiver = receiver or os.getenv("EMAIL_RECEIVER")
        self.smtp_server = smtp_server or os.getenv("SMTP_SERVER")
        port_value = smtp_port if smtp_port is not None else os.getenv("SMTP_PORT")
        self.smtp_port = self._parse_port(port_value)
        self.smtp_factory = smtp_factory
        self.logger = logger or get_logger(self.__class__.__name__)

    def send_email(self, subject: str, body: str, attachment_path: str | Path) -> None:
        """Send an email with the graph attachment."""

        self._validate_configuration()
        if not subject.strip():
            raise ValueError("subject must not be empty")
        if not body.strip():
            raise ValueError("body must not be empty")

        attachment = Path(attachment_path)
        if not attachment.exists():
            raise FileNotFoundError(f"Attachment file does not exist: {attachment}")
        self.logger.info("Preparing BTC report email for %s with attachment %s", self.receiver, attachment)

        message = EmailMessage()
        message["Subject"] = subject
        message["From"] = self.sender
        message["To"] = self.receiver
        message.set_content(body)

        with attachment.open("rb") as file:
            message.add_attachment(
                file.read(),
                maintype="image",
                subtype="png",
                filename=attachment.name,
            )

        try:
            with self.smtp_factory(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.sender, self.password)
                server.send_message(message)
        except (OSError, smtplib.SMTPException) as exc:
            self.logger.error("Failed to send BTC report email: %s", exc)
            raise EmailDeliveryError(f"Failed to send email report: {exc}") from exc

        self.logger.info("Sent BTC report email to %s", self.receiver)

    @staticmethod
    def _parse_port(port_value: int | str | None) -> int | None:
        if port_value in (None, ""):
            return None

        try:
            parsed_port = int(port_value)
        except (TypeError, ValueError) as exc:
            raise EmailConfigurationError("SMTP_PORT must be a valid integer") from exc

        if parsed_port <= 0:
            raise EmailConfigurationError("SMTP_PORT must be greater than zero")

        return parsed_port

    def _validate_configuration(self) -> None:
        missing = [
            name
            for name, value in {
                "EMAIL_SENDER": self.sender,
                "EMAIL_PASSWORD": self.password,
                "EMAIL_RECEIVER": self.receiver,
                "SMTP_SERVER": self.smtp_server,
                "SMTP_PORT": self.smtp_port,
            }.items()
            if value in (None, "")
        ]
        if missing:
            raise EmailConfigurationError(
                "Missing required email configuration: " + ", ".join(missing)
            )
