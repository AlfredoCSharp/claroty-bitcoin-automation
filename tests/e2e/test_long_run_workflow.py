from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone
from email.message import EmailMessage
from unittest.mock import Mock

import pytest

import main
from models.btc_price_record import BTCPriceRecord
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


@pytest.mark.e2e
@pytest.mark.longrun
@pytest.mark.mock_data
def test_long_run_mock_mode_can_simulate_60_minutes(temp_dir, monkeypatch: pytest.MonkeyPatch) -> None:
    run_dir = temp_dir / "2026-04-26_10-00-00"
    output_file = run_dir / "btc_prices_longrun_mock.json"
    graph_file = run_dir / "btc_graph.png"
    sent_messages: list[EmailMessage] = []
    start_time = datetime(2026, 4, 26, 10, 0, 0, tzinfo=timezone.utc)

    FakeDateTime.values = [
        start_time,
        start_time,
        start_time + timedelta(hours=1, seconds=5),
        start_time + timedelta(hours=1, seconds=10),
    ]

    simulated_records = [
        BTCPriceRecord(
            scheduled_at=start_time + timedelta(minutes=minute),
            collected_at=start_time + timedelta(minutes=minute, seconds=2),
            price_usd=50000.0 + minute,
        )
        for minute in range(60)
    ]

    def fake_run_collection(**kwargs):
        service = kwargs["service"]
        for record in simulated_records:
            service.save_record(record)
        return list(simulated_records)

    monkeypatch.setattr(main, "datetime", FakeDateTime)
    monkeypatch.setattr(main, "create_run_output_dir", lambda **kwargs: run_dir)
    monkeypatch.setattr(main, "build_output_filename", lambda: output_file.name)
    monkeypatch.setattr(main, "run_collection", fake_run_collection)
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

    result = main.main(["--duration", "60", "--duration-unit", "minutes", "--interval", "1", "--interval-unit", "minutes"])

    assert result == 0
    assert output_file.exists()
    assert graph_file.exists()
    assert build_run_summary_path(output_file).exists()
    persisted_records = json.loads(output_file.read_text(encoding="utf-8"))
    assert len(persisted_records) == 60
    assert sent_messages


@pytest.mark.e2e
@pytest.mark.longrun
@pytest.mark.live
@pytest.mark.manual
def test_long_run_live_mode_can_run_for_selected_duration(
    temp_dir,
    live_workflow_duration_seconds: float,
    live_workflow_interval_seconds: float,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    run_dir = temp_dir / "2026-04-26_10-00-00"
    output_file = run_dir / "btc_prices_longrun_live.json"
    graph_file = run_dir / "btc_graph.png"
    sent_messages: list[EmailMessage] = []

    monkeypatch.setattr(main, "create_run_output_dir", lambda **kwargs: run_dir)
    monkeypatch.setattr(main, "build_output_filename", lambda: output_file.name)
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

    result = main.main(
        [
            "--duration", str(live_workflow_duration_seconds),
            "--duration-unit", "seconds",
            "--interval", str(live_workflow_interval_seconds),
            "--interval-unit", "seconds",
        ]
    )

    assert result == 0
    assert output_file.exists()
    assert graph_file.exists()
    assert build_run_summary_path(output_file).exists()
