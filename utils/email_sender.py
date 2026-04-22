from __future__ import annotations

import logging
import os
import smtplib
from email.message import EmailMessage
from html import escape
from pathlib import Path
from typing import Callable

from dotenv import load_dotenv

from utils.logger import get_logger

load_dotenv()


DEFAULT_ASSIGNMENT_ITEMS = [
    "Archive the Python code and automated tests into a ZIP file.",
    "Capture a screenshot of the received email in the inbox.",
    "Capture a screenshot of the graph output showing the timestamp and BPI.",
    "Include the generated JSON output file.",
]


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

    def send_email(
        self,
        subject: str,
        body: str,
        attachment_path: str | Path,
        *,
        summary_details: dict[str, str] | None = None,
        assignment_items: list[str] | None = None,
    ) -> None:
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
        message.add_alternative(
            self._build_html_body(
                subject=subject,
                body=body,
                attachment_name=attachment.name,
                summary_details=summary_details,
                assignment_items=assignment_items,
            ),
            subtype="html",
        )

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
    def _build_html_body(
        *,
        subject: str,
        body: str,
        attachment_name: str,
        summary_details: dict[str, str] | None,
        assignment_items: list[str] | None,
    ) -> str:
        detail_cards = ""
        if summary_details:
            cards = []
            for label, value in summary_details.items():
                cards.append(
                    "<div class='stat-card'>"
                    f"<div class='stat-label'>{escape(label)}</div>"
                    f"<div class='stat-value'>{escape(value)}</div>"
                    "</div>"
                )
            detail_cards = f"<div class='stats-grid'>{''.join(cards)}</div>"

        checklist_items = assignment_items or DEFAULT_ASSIGNMENT_ITEMS
        checklist_html = "".join(
            f"<li>{escape(item)}</li>"
            for item in checklist_items
        )

        body_paragraphs = "".join(
            f"<p>{escape(paragraph)}</p>"
            for paragraph in body.splitlines()
            if paragraph.strip()
        )

        return f"""\
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{escape(subject)}</title>
  </head>
  <body style="margin:0; padding:0; background:#1f2329; color:#f3f4f6; font-family:Segoe UI, Helvetica, Arial, sans-serif;">
    <div style="padding:32px 16px; background:radial-gradient(circle at top, #343b45 0%, #1f2329 55%, #181c21 100%);">
      <div style="max-width:760px; margin:0 auto; background:#262b33; border:1px solid #3b424d; border-radius:24px; overflow:hidden; box-shadow:0 18px 60px rgba(0,0,0,0.35);">
        <div style="padding:28px 32px; border-bottom:1px solid #3b424d; background:linear-gradient(135deg, #2f3640 0%, #262b33 100%);">
          <div style="display:inline-block; padding:6px 12px; border-radius:999px; background:#111827; color:#9dd6ff; font-size:12px; font-weight:700; letter-spacing:0.08em; text-transform:uppercase;">Bitcoin Automation</div>
          <h1 style="margin:16px 0 8px; font-size:30px; line-height:1.2; color:#ffffff;">{escape(subject)}</h1>
          <p style="margin:0; color:#b7c0cc; font-size:15px;">Run summary, generated artifacts, and submission checklist in one place.</p>
        </div>
        <div style="padding:32px;">
          <div style="margin-bottom:24px; color:#d8dee8; font-size:15px; line-height:1.7;">
            {body_paragraphs}
          </div>
          {detail_cards}
          <div style="margin-top:24px; padding:24px; border-radius:20px; background:#1b1f25; border:1px solid #343b45;">
            <h2 style="margin:0 0 14px; font-size:20px; color:#ffffff;">Home Assignment Submission Checklist</h2>
            <ol style="margin:0; padding-left:20px; color:#d8dee8; line-height:1.8;">
              {checklist_html}
            </ol>
          </div>
          <div style="margin-top:24px; padding:20px 24px; border-radius:18px; background:#20252c; border:1px solid #343b45;">
            <div style="font-size:13px; letter-spacing:0.08em; text-transform:uppercase; color:#8ea1b5; margin-bottom:8px;">Attachment</div>
            <div style="font-size:16px; color:#ffffff; font-weight:600;">{escape(attachment_name)}</div>
            <div style="margin-top:6px; color:#b7c0cc; font-size:14px;">The generated BTC graph is attached to this email.</div>
          </div>
        </div>
      </div>
    </div>
  </body>
</html>
"""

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
