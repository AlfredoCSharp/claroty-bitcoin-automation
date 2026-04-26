from __future__ import annotations

from datetime import datetime
from importlib import import_module

import pytest

from utils.email_sender import EmailSender


@pytest.mark.e2e
@pytest.mark.email
@pytest.mark.live
@pytest.mark.manual
def test_real_email_is_sent_and_arrives_in_inbox(tmp_path, email_configuration_present) -> None:
    if not email_configuration_present:
        pytest.skip(
            "Real email E2E requires EMAIL_SENDER, EMAIL_PASSWORD, EMAIL_RECEIVER, SMTP_SERVER, and SMTP_PORT."
        )

    try:
        imap_module = import_module("utils.imap_checker")
    except ModuleNotFoundError:
        pytest.skip("utils.imap_checker is not implemented in this repository.")

    IMAPChecker = getattr(imap_module, "IMAPChecker", None)
    if IMAPChecker is None:
        pytest.skip("utils.imap_checker.IMAPChecker is not available in this repository.")

    attachment = tmp_path / "test_report.txt"
    attachment.write_text("Bitcoin automation test artifact", encoding="utf-8")

    unique_subject = (
        "BTC Automation E2E Test "
        f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    )

    sender = EmailSender()
    sender.send_test_results_email(
        subject=unique_subject,
        body="This is a real SMTP + IMAP E2E test.",
        attachment_paths=[attachment],
        summary_details={
            "Test type": "SMTP + IMAP E2E",
            "Attachment": attachment.name,
        },
    )

    checker = IMAPChecker()
    received_email = checker.wait_for_email(
        subject=unique_subject,
        timeout_seconds=90,
        poll_interval_seconds=5,
    )

    assert received_email["Subject"] == unique_subject
