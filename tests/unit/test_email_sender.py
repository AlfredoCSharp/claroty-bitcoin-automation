from __future__ import annotations

from types import SimpleNamespace
from unittest.mock import MagicMock, Mock

import pytest

import tests.conftest as pytest_conftest
from utils.email_sender import EmailConfigurationError, EmailDeliveryError, EmailSender


@pytest.mark.testcase(
    title="Email sender delivers an HTML report with the graph attached",
    action="Send a report email through the SMTP mock using a generated PNG attachment and inspect the outbound message.",
    expected_result="The sender should start TLS, authenticate, send one message, attach the graph, and include the HTML checklist content in the email body.",
)
def test_email_sender_sends_html_message_with_attachment(temp_dir) -> None:
    attachment = temp_dir / "graph.png"
    attachment.write_bytes(b"fake-png")
    json_output = temp_dir / "btc_prices.json"
    json_output.write_text("[]", encoding="utf-8")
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
        extra_attachment_paths=[json_output],
    )

    smtp_factory.assert_called_once_with("smtp.example.com", 587, timeout=30.0)
    smtp_instance.__enter__().starttls.assert_called_once()
    smtp_instance.__enter__().login.assert_called_once_with("sender@example.com", "secret")
    smtp_instance.__enter__().send_message.assert_called_once()
    sent_message = smtp_instance.__enter__().send_message.call_args.args[0]
    attachments = list(sent_message.iter_attachments())
    assert len(attachments) == 2
    assert {item.get_filename() for item in attachments} == {"graph.png", "btc_prices.json"}
    html_part = sent_message.get_body(preferencelist=("html",))
    assert html_part is not None
    html_body = html_part.get_content()
    assert "Max Bitcoin Price" in html_body
    assert "cid:btc-graph-inline" in html_body
    assert "Home Assignment Submission Checklist" in html_body
    assert "Archive the Python code and automated tests into a ZIP file." in html_body


@pytest.mark.testcase(
    title="Email sender delivers a pytest results email with multiple attachments",
    action="Send a pytest-results email through the SMTP mock with JSON and HTML result artifacts attached.",
    expected_result="The sender should attach all supplied artifacts, include the pytest summary HTML body, and send one message successfully.",
)
def test_email_sender_sends_pytest_results_email_with_multiple_attachments(temp_dir) -> None:
    graph = temp_dir / "pytest_btc_graph.png"
    graph.write_bytes(b"fake-png")
    summary_json = temp_dir / "pytest_results_summary.json"
    summary_json.write_text('{"status": "passed"}', encoding="utf-8")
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

    sender.send_test_results_email(
        subject="Pytest Results PASSED",
        body=(
            "Pytest finished with status PASSED.\n"
            "Test run duration: 1h 0m 0s.\n"
            "Maximum BTC price during test run: $50,000.00.\n"
            "Maximum BTC price recorded at: 2026-04-23T00:00:00+00:00."
        ),
        attachment_paths=[graph, summary_json],
    )

    sent_message = smtp_instance.__enter__().send_message.call_args.args[0]
    attachments = list(sent_message.iter_attachments())
    assert len(attachments) == 2
    assert {attachment.get_filename() for attachment in attachments} == {
        "pytest_btc_graph.png",
        "pytest_results_summary.json",
    }
    assert sent_message.get_body(preferencelist=("html",)) is None
    text_body = sent_message.get_body(preferencelist=("plain",))
    assert text_body is not None
    assert "Maximum BTC price during test run: $50,000.00." in text_body.get_content()
    assert "Maximum BTC price recorded at: 2026-04-23T00:00:00+00:00." in text_body.get_content()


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


@pytest.mark.testcase(
    title="Email sender retries transient SMTP disconnects once",
    action="Force the first SMTP attempt to fail with a timeout-like disconnect and let the second attempt succeed.",
    expected_result="The sender should retry once, then deliver the message successfully without raising an error.",
)
def test_email_sender_retries_transient_timeout_failures(temp_dir) -> None:
    attachment = temp_dir / "graph.png"
    attachment.write_bytes(b"fake-png")

    first_smtp_instance = MagicMock()
    first_smtp_instance.__enter__().send_message.side_effect = OSError(
        "Connection unexpectedly closed: The read operation timed out"
    )
    second_smtp_instance = MagicMock()
    smtp_factory = Mock(side_effect=[first_smtp_instance, second_smtp_instance])

    sender = EmailSender(
        sender="sender@example.com",
        password="secret",
        receiver="receiver@example.com",
        smtp_server="smtp.example.com",
        smtp_port=587,
        smtp_factory=smtp_factory,
        smtp_retry_delay_seconds=0,
    )

    sender.send_email("subject", "body", attachment)

    assert smtp_factory.call_count == 2
    first_smtp_instance.__enter__().send_message.assert_called_once()
    second_smtp_instance.__enter__().send_message.assert_called_once()


@pytest.mark.testcase(
    title="Pytest results email is enabled for e2e runs",
    action="Evaluate the pytest post-run email trigger for a collected run that includes e2e tests.",
    expected_result="The results email trigger should return true for e2e runs.",
)
def test_results_email_trigger_returns_true_for_e2e_runs(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("DISABLE_TEST_RESULTS_EMAIL", raising=False)
    config = SimpleNamespace(
        option=SimpleNamespace(markexpr="", keyword=""),
        invocation_params=SimpleNamespace(args=[]),
        _collected_test_types={"e2e"},
        _contains_smoke_tests=False,
        getoption=lambda name: False,
    )

    assert pytest_conftest._should_send_results_email_for_run(config) is True


@pytest.mark.testcase(
    title="Pytest results email is enabled for a default full run",
    action="Evaluate the pytest post-run email trigger for a run started with no positional pytest arguments.",
    expected_result="The results email trigger should return true for the default `python -m pytest` invocation.",
)
def test_results_email_trigger_returns_true_for_default_no_args_run(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("DISABLE_TEST_RESULTS_EMAIL", raising=False)
    config = SimpleNamespace(
        option=SimpleNamespace(markexpr="", keyword=""),
        invocation_params=SimpleNamespace(args=[]),
        _collected_test_types={"unit", "integration"},
        _contains_smoke_tests=False,
        getoption=lambda name: False,
    )

    assert pytest_conftest._should_send_results_email_for_run(config) is True


@pytest.mark.testcase(
    title="Pytest results email is disabled for unit-only runs",
    action="Evaluate the pytest post-run email trigger for a collected run that contains only unit tests.",
    expected_result="The results email trigger should return false for unit-only runs.",
)
def test_results_email_trigger_returns_false_for_unit_only_runs(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("DISABLE_TEST_RESULTS_EMAIL", raising=False)
    config = SimpleNamespace(
        option=SimpleNamespace(markexpr="", keyword=""),
        invocation_params=SimpleNamespace(args=["tests/unit/test_email_sender.py"]),
        _collected_test_types={"unit"},
        _contains_smoke_tests=False,
        getoption=lambda name: False,
    )

    assert pytest_conftest._should_send_results_email_for_run(config) is False
