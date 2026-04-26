from __future__ import annotations

import json
from datetime import datetime, timezone
from email.message import EmailMessage
from pathlib import Path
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

    def ehlo(self) -> None:
        return None

    def starttls(self, *args, **kwargs) -> None:
        return None

    def login(self, sender: str, password: str) -> None:
        return None

    def send_message(self, message: EmailMessage) -> None:
        self.sent_messages.append(message)


@pytest.mark.live_api
@pytest.mark.timeout(20)
@pytest.mark.testcase(
    title="Main workflow completes the happy path and delivers the report email",
    action="Run main.main() for a one-minute collection window using the live API, real local files, a real graph generator, and a fake SMTP transport.",
    expected_result="The workflow should exit successfully, create the JSON file, create the graph file, write the run summary, and send at least one email message.",
)
def test_main_happy_path(
    temp_dir,
    live_btc_payload,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    run_dir = temp_dir / "test_runs" / "2026-04-22_10-00-00"
    output_file = run_dir / "btc_prices_e2e.json"
    graph_file = run_dir / "btc_graph.png"
    sent_messages: list[EmailMessage] = []

    FakeDateTime.values = [
        datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        datetime(2026, 4, 22, 10, 0, 30, tzinfo=timezone.utc),
        datetime(2026, 4, 22, 10, 1, 5, tzinfo=timezone.utc),
        datetime(2026, 4, 22, 10, 1, 10, tzinfo=timezone.utc),
    ]

    monkeypatch.setattr(main, "datetime", FakeDateTime)
    monkeypatch.setattr(main, "create_run_output_dir", lambda **kwargs: run_dir)
    monkeypatch.setattr(main, "build_output_filename", lambda timestamp=None: output_file.name)
    monkeypatch.setattr(
        main,
        "GraphGenerator",
        lambda *, input_file, output_file, file_handler: GraphGenerator(
            input_file=input_file,
            output_file=output_file,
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
    attachments = list(sent_messages[0].iter_attachments())
    assert {attachment.get_filename() for attachment in attachments} == {"btc_graph.png", "btc_prices_e2e.json"}
    html_part = sent_messages[0].get_body(preferencelist=("html",))
    assert html_part is not None
    html_body = html_part.get_content()
    assert "Max Bitcoin Price" in html_body
    assert "cid:btc-graph-inline" in html_body


@pytest.mark.mock_data
@pytest.mark.testcase(
    title="Main workflow writes a run summary when collection fails",
    action="Run main.main() while the API request layer raises a network exception during collection.",
    expected_result="The workflow should raise BTCServiceError and still write the run summary artifact for troubleshooting.",
)
def test_main_collection_failure_summary(
    temp_dir,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    run_dir = temp_dir / "test_runs" / "2026-04-22_10-00-00"
    output_file = run_dir / "btc_prices_failure.json"

    FakeDateTime.values = [
        datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        datetime(2026, 4, 22, 10, 0, 5, tzinfo=timezone.utc),
        datetime(2026, 4, 22, 10, 0, 6, tzinfo=timezone.utc),
    ]

    monkeypatch.setattr(main, "datetime", FakeDateTime)
    monkeypatch.setattr(main, "create_run_output_dir", lambda **kwargs: run_dir)
    monkeypatch.setattr(main, "build_output_filename", lambda timestamp=None: output_file.name)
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
def test_main_graph_failure_summary(
    temp_dir,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    run_dir = temp_dir / "test_runs" / "2026-04-22_10-00-00"
    output_file = run_dir / "btc_prices_graph_failure.json"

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
    monkeypatch.setattr(main, "create_run_output_dir", lambda **kwargs: run_dir)
    monkeypatch.setattr(main, "build_output_filename", lambda timestamp=None: output_file.name)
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


@pytest.mark.live_api
@pytest.mark.assignment_live
@pytest.mark.timeout(20)
@pytest.mark.testcase(
    title="Live assignment workflow collects Coinbase BTC spot prices for a configurable runtime, generates a graph, and prepares the rich email report",
    action="Call the live Coinbase spot-price endpoint repeatedly through the real workflow, persist each BTC/USD sample to JSON at the configured interval, generate the BPI graph at the end of the run, and compose the rich HTML email report.",
    expected_result="The workflow should collect one or more live BTC/USD samples, persist them to JSON, generate the graph and graph metadata, and produce an email whose HTML shows the max Bitcoin price and generated graph in the top section.",
)
def test_live_assignment_workflow(
    temp_dir,
    live_workflow_duration_seconds: float,
    live_workflow_interval_seconds: float,
    monkeypatch: pytest.MonkeyPatch,
    report_payloads,
) -> None:
    run_dir = temp_dir / "test_runs" / "2026-04-22_10-00-00"
    output_file = run_dir / "btc_prices_assignment_live.json"
    sent_messages: list[EmailMessage] = []

    def fixed_output_filename(timestamp=None) -> str:
        return output_file.name

    monkeypatch.setattr(main, "create_run_output_dir", lambda **kwargs: run_dir)
    monkeypatch.setattr(main, "build_output_filename", fixed_output_filename)
    monkeypatch.setattr(
        main,
        "GraphGenerator",
        lambda *, input_file, output_file, file_handler: GraphGenerator(
            input_file=input_file,
            output_file=output_file,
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

    try:
        result = main.main(
            [
                "--duration", str(live_workflow_duration_seconds),
                "--duration-unit", "seconds",
                "--interval", str(live_workflow_interval_seconds),
                "--interval-unit", "seconds",
            ]
        )
    except BTCServiceError as exc:
        pytest.skip(f"Live Coinbase API is unavailable for this run: {exc}")

    assert result == 0
    assert output_file.exists()
    graph_file = run_dir / "btc_graph.png"
    assert graph_file.exists()
    assert build_run_summary_path(output_file).exists()
    assert sent_messages
    attachments = list(sent_messages[0].iter_attachments())
    assert {attachment.get_filename() for attachment in attachments} == {
        "btc_graph.png",
        "btc_prices_assignment_live.json",
    }

    persisted_records = json.loads(output_file.read_text(encoding="utf-8"))
    assert isinstance(persisted_records, list)
    assert len(persisted_records) >= 1
    assert all("price_usd" in record for record in persisted_records)
    assert all(float(record["price_usd"]) > 0 for record in persisted_records)

    html_part = sent_messages[0].get_body(preferencelist=("html",))
    assert html_part is not None
    html_body = html_part.get_content()
    assert "Max Bitcoin Price" in html_body
    assert "Generated Graph" in html_body
    assert "cid:btc-graph-inline" in html_body

    metadata_path = Path(str(graph_file)).with_suffix(".meta.json")
    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    max_price = float(metadata["max_price_record"]["price_usd"])
    report_payloads(
        request_json={
            "coinbase_endpoint": "https://api.coinbase.com/v2/prices/BTC-USD/spot",
            "duration_seconds": live_workflow_duration_seconds,
            "interval_seconds": live_workflow_interval_seconds,
        },
        response_json={
            "records_collected": len(persisted_records),
            "max_price_usd": max_price,
            "output_file": str(output_file),
            "graph_file": str(graph_file),
            "graph_metadata_file": str(metadata_path),
            "run_summary_file": str(build_run_summary_path(output_file)),
        },
        actual_result=(
            "PASS: The live Coinbase workflow collected BTC/USD spot data, saved each sample to JSON, "
            "generated the graph, and produced a rich HTML email showing the max Bitcoin price and graph."
        ),
    )
