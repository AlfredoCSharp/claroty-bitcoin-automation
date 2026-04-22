from __future__ import annotations

from datetime import datetime, timezone
from unittest.mock import Mock

import pytest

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


def test_run_collection_rejects_invalid_duration() -> None:
    with pytest.raises(ValueError, match="duration_minutes"):
        main.run_collection(service=Mock(), duration_minutes=0, interval_seconds=1, logger=Mock())
