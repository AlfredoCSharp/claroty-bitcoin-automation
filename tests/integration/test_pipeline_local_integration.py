from __future__ import annotations

import json
from datetime import datetime, timezone
from email.message import EmailMessage
from pathlib import Path
from unittest.mock import Mock

import pytest

import main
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


@pytest.mark.integration
def test_local_pipeline_creates_json_graph_and_summary(temp_dir, monkeypatch: pytest.MonkeyPatch) -> None:
    run_dir = temp_dir / "2026-04-26_10-00-00"
    output_file = run_dir / "btc_prices_pipeline_local.json"
    graph_file = run_dir / "btc_graph.png"
    sent_messages: list[EmailMessage] = []

    FakeDateTime.values = [
        datetime(2026, 4, 26, 10, 0, 0, tzinfo=timezone.utc),
        datetime(2026, 4, 26, 10, 0, 0, tzinfo=timezone.utc),
        datetime(2026, 4, 26, 10, 1, 0, tzinfo=timezone.utc),
        datetime(2026, 4, 26, 10, 1, 5, tzinfo=timezone.utc),
    ]

    response = Mock()
    response.raise_for_status.return_value = None
    response.json.return_value = {"data": {"amount": "50000.12", "base": "BTC", "currency": "USD"}}

    monkeypatch.setattr(main, "datetime", FakeDateTime)
    monkeypatch.setattr(main, "create_run_output_dir", lambda **kwargs: run_dir)
    monkeypatch.setattr(main, "build_output_filename", lambda: output_file.name)
    monkeypatch.setattr("api.bitcoin_client.requests.get", Mock(return_value=response))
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
    persisted_records = json.loads(output_file.read_text(encoding="utf-8"))
    assert len(persisted_records) == 1
