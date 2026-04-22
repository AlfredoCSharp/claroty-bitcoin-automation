from __future__ import annotations

from datetime import datetime, timezone
from unittest.mock import Mock

import pytest

import main
from api.bitcoin_client import BTCClient
from bl.bitcoin_service import BTCService
from models.btc_price_record import BTCPriceRecord
from utils.file_handler import FileHandler


@pytest.mark.mock_data
@pytest.mark.testcase(
    title="Collection loop saves each sampled record during a timed run",
    action="Run the main collection loop for one minute with a thirty-second interval using mocked time, service, logger, and sleep dependencies.",
    expected_result="The loop should collect two records, save each one, sleep between cycles, and log the waiting message.",
)
def test_collection_loop_collects_and_saves_records_for_each_interval() -> None:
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


@pytest.mark.mock_data
@pytest.mark.testcase(
    title="Collection loop skips sleeping when the interval is zero",
    action="Run the collection loop with an interval of zero seconds using mocked service and timing helpers.",
    expected_result="The loop should collect one record and complete without calling the sleep function.",
)
def test_collection_loop_does_not_sleep_when_interval_is_zero_seconds() -> None:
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


@pytest.mark.live_api
@pytest.mark.timeout(20)
@pytest.mark.testcase(
    title="Collection loop stores a live API record without sleeping",
    action="Run the collection loop once against the live API with zero interval and a real FileHandler output path.",
    expected_result="The loop should return one timezone-aware record with a positive price and should not sleep between iterations.",
)
def test_collection_loop_collects_one_live_api_record_without_sleeping(temp_dir, live_btc_payload) -> None:
    now_values = iter([
        datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        datetime(2026, 4, 22, 10, 1, 0, tzinfo=timezone.utc),
    ])
    service = BTCService(
        client=BTCClient(max_retries=2, retry_delay_seconds=1),
        file_handler=FileHandler(output_file=temp_dir / "run_collection_live.json"),
        now_provider=lambda: datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
    )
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

    assert len(collected) == 1
    assert collected[0].price_usd > 0
    assert collected[0].timestamp.tzinfo is not None
    sleep.assert_not_called()


@pytest.mark.testcase(
    title="Collection loop rejects invalid duration input",
    action="Call main.run_collection() with a duration of zero minutes.",
    expected_result="The function should raise ValueError indicating that duration_minutes must be positive.",
)
def test_collection_loop_rejects_non_positive_duration_minutes() -> None:
    with pytest.raises(ValueError, match="duration_minutes"):
        main.run_collection(service=Mock(), duration_minutes=0, interval_seconds=1, logger=Mock())
