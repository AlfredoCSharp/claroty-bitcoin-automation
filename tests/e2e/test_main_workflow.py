from __future__ import annotations

from datetime import datetime, timezone
from email.message import EmailMessage
from unittest.mock import Mock

import pytest
import requests

import main
from bl.bitcoin_service import BTCServiceError
from utils.email_sender import EmailSender
from utils.graph_generator import GraphGenerator
from utils.run_summary import build_run_summary_path


class FakeDateTime:
    values: list[datetime] = []

    @classmethod
    def now(cls) -> datetime:
        if not cls.values:
            raise AssertionError("FakeDateTime ran out of values")
        return cls.values.pop(0)


class FakeSMTP:
    def __init__(self, sent_messages: list[EmailMessage], host: str, port: int) -> None:
        self.sent_messages = sent_messages
        self.host = host
        self.port = port

    def __enter__(self) -> "FakeSMTP":
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        return None

    def starttls(self) -> None:
        return None

    def login(self, sender: str, password: str) -> None:
        return None

    def send_message(self, message: EmailMessage) -> None:
        self.sent_messages.append(message)


@pytest.mark.live_api
@pytest.mark.testcase(
    title="Main workflow completes the happy path and delivers the report email",
    action="Run main.main() for a one-minute collection window using the live API, real local files, a real graph generator, and a fake SMTP transport.",
    expected_result="The workflow should exit successfully, create the JSON file, create the graph file, write the run summary, and send at least one email message.",
)
def test_main_workflow_completes_happy_path_with_real_files_graph_and_email(
    temp_dir,
    live_btc_payload,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    output_file = temp_dir / "btc_prices_e2e.json"
    graph_file = temp_dir / "btc_graph_e2e.png"
    sent_messages: list[EmailMessage] = []

    FakeDateTime.values = [
        datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        datetime(2026, 4, 22, 10, 0, 30, tzinfo=timezone.utc),
        datetime(2026, 4, 22, 10, 1, 5, tzinfo=timezone.utc),
        datetime(2026, 4, 22, 10, 1, 10, tzinfo=timezone.utc),
    ]

    monkeypatch.setattr(main, "datetime", FakeDateTime)
    monkeypatch.setattr(main, "build_output_filename", lambda: str(output_file))
    monkeypatch.setattr(
        main,
        "GraphGenerator",
        lambda *, input_file, file_handler: GraphGenerator(
            input_file=input_file,
            output_file=graph_file,
            file_handler=file_handler,
        ),
    )
    monkeypatch.setattr(
        main,
        "EmailSender",
        lambda: EmailSender(
            sender="sender@example.com",
            password="secret",
            receiver="receiver@example.com",
            smtp_server="smtp.example.com",
            smtp_port=587,
            smtp_factory=lambda host, port: FakeSMTP(sent_messages, host, port),
        ),
    )

    result = main.main(["--duration", "1", "--interval", "0"])

    assert result == 0
    assert output_file.exists()
    assert graph_file.exists()
    assert build_run_summary_path(output_file).exists()
    assert sent_messages


@pytest.mark.mock_data
@pytest.mark.testcase(
    title="Main workflow writes a run summary when collection fails",
    action="Run main.main() while the API request layer raises a network exception during collection.",
    expected_result="The workflow should raise BTCServiceError and still write the run summary artifact for troubleshooting.",
)
def test_main_workflow_writes_run_summary_when_collection_fails(
    temp_dir,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    output_file = temp_dir / "btc_prices_failure.json"

    FakeDateTime.values = [
        datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        datetime(2026, 4, 22, 10, 0, 5, tzinfo=timezone.utc),
        datetime(2026, 4, 22, 10, 0, 6, tzinfo=timezone.utc),
    ]

    monkeypatch.setattr(main, "datetime", FakeDateTime)
    monkeypatch.setattr(main, "build_output_filename", lambda: str(output_file))
    monkeypatch.setattr(
        "api.bitcoin_client.requests.get",
        Mock(side_effect=requests.RequestException("network down")),
    )

    with pytest.raises(BTCServiceError, match="Failed to collect BTC record"):
        main.main(["--duration", "1", "--interval", "0"])

    assert build_run_summary_path(output_file).exists()


@pytest.mark.mock_data
@pytest.mark.testcase(
    title="Main workflow writes a run summary when graph generation fails",
    action="Run main.main() with successful collection data but replace the graph generator with a failing implementation.",
    expected_result="The workflow should raise the graph-generation error and still persist the run summary artifact.",
)
def test_main_workflow_writes_run_summary_when_graph_generation_fails(
    temp_dir,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    output_file = temp_dir / "btc_prices_graph_failure.json"

    FakeDateTime.values = [
        datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        datetime(2026, 4, 22, 10, 1, 0, tzinfo=timezone.utc),
        datetime(2026, 4, 22, 10, 1, 5, tzinfo=timezone.utc),
    ]

    response = Mock()
    response.raise_for_status.return_value = None
    response.json.return_value = {"data": {"amount": "50000.12"}}

    monkeypatch.setattr(main, "datetime", FakeDateTime)
    monkeypatch.setattr(main, "build_output_filename", lambda: str(output_file))
    monkeypatch.setattr("api.bitcoin_client.requests.get", Mock(return_value=response))

    class BrokenGraphGenerator:
        metadata_output_path = temp_dir / "broken_graph.meta.json"

        def __init__(self, *args, **kwargs) -> None:
            pass

        def generate_graph(self) -> str:
            raise RuntimeError("graph failed")

    monkeypatch.setattr(main, "GraphGenerator", BrokenGraphGenerator)

    with pytest.raises(RuntimeError, match="graph failed"):
        main.main(["--duration", "1", "--interval", "0"])

    assert build_run_summary_path(output_file).exists()
