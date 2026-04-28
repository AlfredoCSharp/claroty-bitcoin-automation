from __future__ import annotations

from datetime import datetime, timedelta, timezone
from unittest.mock import Mock

import pytest

import main
from models.btc_price_record import BTCPriceRecord


def _record_for_time(scheduled_at: datetime, *, price_usd: float = 50000.0) -> BTCPriceRecord:
    return BTCPriceRecord(
        scheduled_at=scheduled_at,
        collected_at=scheduled_at,
        price_usd=price_usd,
    )


@pytest.mark.unit
def test_collection_rejects_missing_duration() -> None:
    with pytest.raises(ValueError, match="Either duration_minutes or duration_seconds must be provided"):
        main.run_collection(service=Mock(), interval_seconds=1, logger=Mock())


@pytest.mark.unit
def test_collection_rejects_non_positive_duration() -> None:
    with pytest.raises(ValueError, match="duration_seconds must be greater than zero"):
        main.run_collection(
            service=Mock(),
            duration_seconds=0,
            interval_seconds=1,
            logger=Mock(),
        )


@pytest.mark.unit
def test_collection_rejects_negative_interval() -> None:
    with pytest.raises(ValueError, match="interval_seconds must be zero or greater"):
        main.run_collection(
            service=Mock(),
            duration_seconds=60,
            interval_seconds=-1,
            logger=Mock(),
        )


@pytest.mark.unit
def test_collection_collects_records_on_schedule() -> None:
    start_time = datetime(2026, 4, 26, 10, 0, 0, tzinfo=timezone.utc)
    service = Mock()
    service.collect_single_record.side_effect = [
        _record_for_time(start_time),
        _record_for_time(start_time + timedelta(seconds=30)),
    ]

    collected = main.run_collection(
        service=service,
        duration_seconds=60,
        interval_seconds=30,
        logger=Mock(),
        sleep_func=lambda _: None,
        now_provider=lambda: start_time,
    )

    assert len(collected) == 2
    assert service.collect_single_record.call_count == 2
    assert service.save_record.call_count == 2


@pytest.mark.unit
def test_collection_passes_scheduled_at_to_service() -> None:
    start_time = datetime(2026, 4, 26, 10, 0, 0, tzinfo=timezone.utc)
    service = Mock()
    service.collect_single_record.side_effect = [
        _record_for_time(start_time),
        _record_for_time(start_time + timedelta(seconds=30)),
    ]

    main.run_collection(
        service=service,
        duration_seconds=60,
        interval_seconds=30,
        logger=Mock(),
        sleep_func=lambda _: None,
        now_provider=lambda: start_time,
    )

    assert service.collect_single_record.call_args_list[0].kwargs["scheduled_at"] == start_time
    assert service.collect_single_record.call_args_list[1].kwargs["scheduled_at"] == start_time + timedelta(seconds=30)


@pytest.mark.unit
def test_collection_uses_fixed_schedule_not_arrival_time() -> None:
    start_time = datetime(2026, 4, 26, 10, 0, 0, tzinfo=timezone.utc)
    service = Mock()
    delayed_records = [
        BTCPriceRecord(
            scheduled_at=start_time,
            collected_at=start_time + timedelta(seconds=12),
            price_usd=50000.0,
        ),
        BTCPriceRecord(
            scheduled_at=start_time + timedelta(seconds=30),
            collected_at=start_time + timedelta(seconds=51),
            price_usd=50010.0,
        ),
        BTCPriceRecord(
            scheduled_at=start_time + timedelta(seconds=60),
            collected_at=start_time + timedelta(seconds=87),
            price_usd=50020.0,
        ),
    ]
    service.collect_single_record.side_effect = delayed_records

    main.run_collection(
        service=service,
        duration_seconds=90,
        interval_seconds=30,
        logger=Mock(),
        sleep_func=lambda _: None,
        now_provider=lambda: start_time,
    )

    scheduled_calls = [call.kwargs["scheduled_at"] for call in service.collect_single_record.call_args_list]
    assert scheduled_calls == [
        start_time,
        start_time + timedelta(seconds=30),
        start_time + timedelta(seconds=60),
    ]

