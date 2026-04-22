from __future__ import annotations

from datetime import datetime, timezone
from unittest.mock import Mock

import main
from models.btc_price_record import BTCPriceRecord


def test_run_collection_collects_and_saves_records() -> None:
    now_values = iter([
        datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        datetime(2026, 4, 22, 10, 0, 30, tzinfo=timezone.utc),
        datetime(2026, 4, 22, 10, 0, 30, tzinfo=timezone.utc),
        datetime(2026, 4, 22, 10, 1, 0, tzinfo=timezone.utc),
        datetime(2026, 4, 22, 10, 1, 0, tzinfo=timezone.utc),
    ])
    record = BTCPriceRecord(
        timestamp=datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        price_usd=50000.0,
    )
    service = Mock()
    service.collect_single_record.return_value = record
    logger = Mock()
    sleep = Mock()

    collected = main.run_collection(
        service=service,
        duration_minutes=1,
        interval_seconds=30,
        logger=logger,
        sleep_func=sleep,
        now_provider=lambda: next(now_values),
    )

    assert collected == [record, record]
    assert service.collect_single_record.call_count == 2
    assert service.save_record.call_count == 2
    sleep.assert_called_with(30)
    logger.info.assert_any_call("Waiting %s seconds before the next collection cycle", 30)


def test_run_collection_does_not_sleep_when_interval_is_zero() -> None:
    now_values = iter([
        datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        datetime(2026, 4, 22, 10, 1, 0, tzinfo=timezone.utc),
    ])
    record = BTCPriceRecord(
        timestamp=datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        price_usd=50000.0,
    )
    service = Mock()
    service.collect_single_record.return_value = record
    logger = Mock()
    sleep = Mock()

    collected = main.run_collection(
        service=service,
        duration_minutes=1,
        interval_seconds=0,
        logger=logger,
        sleep_func=sleep,
        now_provider=lambda: next(now_values),
    )

    assert collected == [record]
    sleep.assert_not_called()


def test_main_orchestrates_dependencies(monkeypatch) -> None:
    file_handler_instance = Mock()
    file_handler_instance.get_max_price.return_value = 54321.0
    service_instance = Mock()
    graph_generator_instance = Mock()
    graph_generator_instance.generate_graph.return_value = "btc_graph.png"
    email_sender_instance = Mock()

    monkeypatch.setattr(main, "build_output_filename", Mock(return_value="btc_prices_test.json"))
    monkeypatch.setattr(main, "FileHandler", Mock(return_value=file_handler_instance))
    monkeypatch.setattr(main, "BTCClient", Mock(return_value=Mock()))
    monkeypatch.setattr(main, "BTCService", Mock(return_value=service_instance))
    monkeypatch.setattr(main, "GraphGenerator", Mock(return_value=graph_generator_instance))
    monkeypatch.setattr(main, "EmailSender", Mock(return_value=email_sender_instance))
    monkeypatch.setattr(main, "get_logger", Mock(return_value=Mock()))
    monkeypatch.setattr(main, "run_collection", Mock(return_value=[]))

    result = main.main(["--duration", "1", "--interval", "5"])

    assert result == 0
    main.run_collection.assert_called_once()
    graph_generator_instance.generate_graph.assert_called_once()
    file_handler_instance.get_max_price.assert_called_once()
    email_sender_instance.send_email.assert_called_once_with(
        subject="BTC Price Report",
        body="Maximum BTC price in the last run: 54321.0 USD",
        attachment_path="btc_graph.png",
    )
