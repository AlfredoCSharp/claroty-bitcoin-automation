from __future__ import annotations

import logging
import mimetypes
import os
import ssl
import time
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
        smtp_timeout_seconds: int | str | None = None,
        smtp_factory: Callable[..., smtplib.SMTP] = smtplib.SMTP,
        logger: logging.Logger | None = None,
        smtp_retry_attempts: int = 3,
        smtp_retry_delay_seconds: float = 1.0,
    ) -> None:
        self.sender = sender or os.getenv("EMAIL_SENDER")
        self.password = password or os.getenv("EMAIL_PASSWORD")
        self.receiver = receiver or os.getenv("EMAIL_RECEIVER")
        self.smtp_server = smtp_server or os.getenv("SMTP_SERVER")
        port_value = smtp_port if smtp_port is not None else os.getenv("SMTP_PORT")
        self.smtp_port = self._parse_port(port_value)
        timeout_value = (
            smtp_timeout_seconds
            if smtp_timeout_seconds is not None
            else os.getenv("SMTP_TIMEOUT_SECONDS", "30")
        )
        self.smtp_timeout_seconds = self._parse_timeout(timeout_value)
        self.smtp_factory = smtp_factory
        self.logger = logger or get_logger(self.__class__.__name__)
        self.smtp_retry_attempts = max(1, int(smtp_retry_attempts))
        self.smtp_retry_delay_seconds = max(0.0, float(smtp_retry_delay_seconds))

    def send_email(
        self,
        subject: str,
        body: str,
        attachment_path: str | Path,
        *,
        summary_details: dict[str, str] | None = None,
        assignment_items: list[str] | None = None,
        extra_attachment_paths: list[str | Path] | None = None,
    ) -> None:
        """Send an email with the graph attachment."""

        self._validate_configuration()
        primary_attachment = Path(attachment_path)
        extra_attachments = [Path(path) for path in (extra_attachment_paths or [])]
        attachments = [primary_attachment, *extra_attachments]
        self._validate_message_inputs(subject=subject, body=body, attachment_paths=attachments)
        self.logger.info(
            "Preparing BTC report email for %s with %s attachment(s)",
            self.receiver,
            len(attachments),
        )
        inline_image_cid = "btc-graph-inline"

        message = EmailMessage()
        message["Subject"] = subject
        message["From"] = self.sender
        message["To"] = self.receiver
        message.set_content(body)
        message.add_alternative(
            self._build_html_body(
                subject=subject,
                body=body,
                attachment_name=primary_attachment.name,
                summary_details=summary_details,
                assignment_items=assignment_items,
                inline_image_cid=inline_image_cid,
            ),
            subtype="html",
        )
        self._attach_inline_related_image(
            message=message,
            attachment_path=primary_attachment,
            content_id=inline_image_cid,
        )
        for attachment in attachments:
            self._attach_file(message, attachment)
        self._deliver_message(message=message, failure_context="email report")

    def send_test_results_email(
        self,
        *,
        subject: str,
        body: str,
        attachment_paths: list[str | Path],
        summary_details: dict[str, str] | None = None,
        inline_image_path: str | Path | None = None,
    ) -> None:
        """Send an email that summarizes a pytest execution and includes result artifacts."""

        self._validate_configuration()
        attachments = [Path(path) for path in attachment_paths]
        self._validate_message_inputs(subject=subject, body=body, attachment_paths=attachments)
        self.logger.info(
            "Preparing pytest results email for %s with %s attachment(s)",
            self.receiver,
            len(attachments),
        )

        message = EmailMessage()
        message["Subject"] = subject
        message["From"] = self.sender
        message["To"] = self.receiver
        message.set_content(body)

        for attachment in attachments:
            self._attach_file(message, attachment)

        self._deliver_message(message=message, failure_context="pytest results email")

    @staticmethod
    def _build_html_body(
        *,
        subject: str,
        body: str,
        attachment_name: str,
        summary_details: dict[str, str] | None,
        assignment_items: list[str] | None,
        inline_image_cid: str | None = None,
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
        max_price_value = (
            summary_details.get("Max BTC price")
            if summary_details and "Max BTC price" in summary_details
            else "Not available"
        )
        graph_panel = (
            f"<img src='cid:{escape(inline_image_cid)}' alt='Bitcoin Price Index graph' "
            "style='display:block; width:100%; max-width:100%; border-radius:18px; border:1px solid #3b424d;'>"
            if inline_image_cid
            else f"<div style='padding:28px; color:#b7c0cc;'>Attached graph: {escape(attachment_name)}</div>"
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
          <div style="display:flex; gap:20px; align-items:stretch; flex-wrap:wrap; margin-bottom:24px;">
            <div style="flex:1 1 220px; min-width:220px; padding:24px; border-radius:22px; background:#111827; border:1px solid #3b424d;">
              <div style="font-size:13px; letter-spacing:0.08em; text-transform:uppercase; color:#8ea1b5; margin-bottom:12px;">Max Bitcoin Price</div>
              <div style="font-size:34px; line-height:1.1; color:#ffffff; font-weight:700;">{escape(max_price_value)}</div>
              <div style="margin-top:10px; color:#b7c0cc; font-size:14px;">Peak BTC price observed during this collection run.</div>
            </div>
            <div style="flex:2 1 420px; min-width:320px; padding:18px; border-radius:22px; background:#151a21; border:1px solid #3b424d;">
              <div style="font-size:13px; letter-spacing:0.08em; text-transform:uppercase; color:#8ea1b5; margin-bottom:12px;">Generated Graph</div>
              {graph_panel}
            </div>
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
    def _build_test_results_html_body(
        *,
        subject: str,
        body: str,
        attachment_names: list[str],
        summary_details: dict[str, str] | None,
        inline_image_cid: str | None = None,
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

        body_paragraphs = "".join(
            f"<p>{escape(paragraph)}</p>"
            for paragraph in body.splitlines()
            if paragraph.strip()
        )
        attachment_items = "".join(
            f"<li>{escape(name)}</li>"
            for name in attachment_names
        )
        max_price_value = (
            summary_details.get("Max BTC price during test run")
            if summary_details and "Max BTC price during test run" in summary_details
            else "Not available"
        )
        graph_panel = (
            f"<img src='cid:{escape(inline_image_cid)}' alt='Bitcoin price graph for pytest session' "
            "style='display:block; width:100%; max-width:100%; border-radius:18px; border:1px solid #334155;'>"
            if inline_image_cid
            else "<div style='padding:28px; color:#cbd5e1;'>Bitcoin graph attached as a PNG artifact.</div>"
        )

        return f"""\
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{escape(subject)}</title>
  </head>
  <body style="margin:0; padding:0; background:#161b22; color:#e5e7eb; font-family:Segoe UI, Helvetica, Arial, sans-serif;">
    <div style="padding:32px 16px; background:radial-gradient(circle at top, #243447 0%, #161b22 55%, #10151b 100%);">
      <div style="max-width:780px; margin:0 auto; background:#1f2933; border:1px solid #334155; border-radius:24px; overflow:hidden; box-shadow:0 18px 60px rgba(0,0,0,0.35);">
        <div style="padding:28px 32px; border-bottom:1px solid #334155; background:linear-gradient(135deg, #243447 0%, #1f2933 100%);">
          <div style="display:inline-block; padding:6px 12px; border-radius:999px; background:#0f172a; color:#7dd3fc; font-size:12px; font-weight:700; letter-spacing:0.08em; text-transform:uppercase;">Pytest Results</div>
          <h1 style="margin:16px 0 8px; font-size:30px; line-height:1.2; color:#ffffff;">{escape(subject)}</h1>
          <p style="margin:0; color:#cbd5e1; font-size:15px;">Automated test execution summary with attached artifacts.</p>
        </div>
        <div style="padding:32px;">
          <div style="margin-bottom:24px; color:#dbe4ee; font-size:15px; line-height:1.7;">
            {body_paragraphs}
          </div>
          <div style="display:flex; gap:20px; align-items:stretch; flex-wrap:wrap; margin-bottom:24px;">
            <div style="flex:1 1 220px; min-width:220px; padding:24px; border-radius:22px; background:#0f172a; border:1px solid #334155;">
              <div style="font-size:13px; letter-spacing:0.08em; text-transform:uppercase; color:#93c5fd; margin-bottom:12px;">Max Bitcoin Price</div>
              <div style="font-size:34px; line-height:1.1; color:#ffffff; font-weight:700;">{escape(max_price_value)}</div>
              <div style="margin-top:10px; color:#cbd5e1; font-size:14px;">Peak BTC price captured during the pytest session window.</div>
            </div>
            <div style="flex:2 1 420px; min-width:320px; padding:18px; border-radius:22px; background:#111827; border:1px solid #334155;">
              <div style="font-size:13px; letter-spacing:0.08em; text-transform:uppercase; color:#93c5fd; margin-bottom:12px;">Bitcoin Price Graph</div>
              {graph_panel}
            </div>
          </div>
          {detail_cards}
          <div style="margin-top:24px; padding:24px; border-radius:20px; background:#111827; border:1px solid #334155;">
            <h2 style="margin:0 0 14px; font-size:20px; color:#ffffff;">Attached Files</h2>
            <ul style="margin:0; padding-left:20px; color:#dbe4ee; line-height:1.8;">
              {attachment_items}
            </ul>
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

    @staticmethod
    def _parse_timeout(timeout_value: int | str | None) -> float:
        if timeout_value in (None, ""):
            return 30.0

        try:
            parsed_timeout = float(timeout_value)
        except (TypeError, ValueError) as exc:
            raise EmailConfigurationError("SMTP_TIMEOUT_SECONDS must be a valid number") from exc

        if parsed_timeout <= 0:
            raise EmailConfigurationError("SMTP_TIMEOUT_SECONDS must be greater than zero")

        return parsed_timeout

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

    @staticmethod
    def _validate_message_inputs(
        *,
        subject: str,
        body: str,
        attachment_paths: list[Path],
    ) -> None:
        if not subject.strip():
            raise ValueError("subject must not be empty")
        if not body.strip():
            raise ValueError("body must not be empty")
        if not attachment_paths:
            raise ValueError("at least one attachment is required")
        for attachment in attachment_paths:
            if not attachment.exists():
                raise FileNotFoundError(f"Attachment file does not exist: {attachment}")

    @staticmethod
    def _attach_file(message: EmailMessage, attachment_path: Path) -> None:
        mime_type, _ = mimetypes.guess_type(attachment_path.name)
        if mime_type:
            maintype, subtype = mime_type.split("/", maxsplit=1)
        else:
            maintype, subtype = "application", "octet-stream"

        with attachment_path.open("rb") as file:
            message.add_attachment(
                file.read(),
                maintype=maintype,
                subtype=subtype,
                filename=attachment_path.name,
            )

    @staticmethod
    def _attach_inline_related_image(*, message: EmailMessage, attachment_path: Path, content_id: str) -> None:
        html_part = message.get_body(preferencelist=("html",))
        if html_part is None:
            return

        mime_type, _ = mimetypes.guess_type(attachment_path.name)
        if mime_type != "image/png":
            return

        with attachment_path.open("rb") as file:
            html_part.add_related(
                file.read(),
                maintype="image",
                subtype="png",
                cid=f"<{content_id}>",
                disposition="inline",
                filename=attachment_path.name,
            )

    def _deliver_message(self, *, message: EmailMessage, failure_context: str) -> None:
        last_error: Exception | None = None
        for attempt in range(1, self.smtp_retry_attempts + 1):
            try:
                self.logger.info(
                    "Opening SMTP connection to %s:%s with timeout=%ss for %s (attempt %s/%s)",
                    self.smtp_server,
                    self.smtp_port,
                    self.smtp_timeout_seconds,
                    failure_context,
                    attempt,
                    self.smtp_retry_attempts,
                )
                with self._create_smtp_client() as server:
                    self.logger.info("Starting TLS for %s", failure_context)
                    server.ehlo()
                    server.starttls(context=ssl.create_default_context())
                    server.ehlo()
                    self.logger.info("Authenticating SMTP session for %s", failure_context)
                    server.login(self.sender, self.password)
                    self.logger.info("Sending SMTP message for %s", failure_context)
                    server.send_message(message)
            except (OSError, smtplib.SMTPException) as exc:
                last_error = exc
                if attempt < self.smtp_retry_attempts and self._is_transient_smtp_error(exc):
                    self.logger.warning(
                        "Transient SMTP failure while sending %s on attempt %s/%s: %s",
                        failure_context,
                        attempt,
                        self.smtp_retry_attempts,
                        exc,
                    )
                    time.sleep(self.smtp_retry_delay_seconds)
                    continue

                self.logger.error("Failed to send %s: %s", failure_context, exc)
                raise EmailDeliveryError(f"Failed to send {failure_context}: {exc}") from exc
            else:
                self.logger.info("Sent %s to %s", failure_context, self.receiver)
                return

        if last_error is not None:
            self.logger.error("Failed to send %s after retries: %s", failure_context, last_error)
            raise EmailDeliveryError(f"Failed to send {failure_context}: {last_error}") from last_error

    def _create_smtp_client(self) -> smtplib.SMTP:
        try:
            return self.smtp_factory(
                self.smtp_server,
                self.smtp_port,
                timeout=self.smtp_timeout_seconds,
            )
        except TypeError:
            return self.smtp_factory(self.smtp_server, self.smtp_port)

    @staticmethod
    def _is_transient_smtp_error(exc: BaseException) -> bool:
        transient_markers = (
            "timed out",
            "timeout",
            "temporarily unavailable",
            "connection unexpectedly closed",
            "connection reset",
            "forcibly closed",
            "server disconnected",
        )
        message = str(exc).lower()
        return isinstance(
            exc,
            (
                TimeoutError,
                ConnectionError,
                smtplib.SMTPServerDisconnected,
                smtplib.SMTPConnectError,
            ),
        ) or any(marker in message for marker in transient_markers)
