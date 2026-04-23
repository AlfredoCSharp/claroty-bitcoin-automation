from __future__ import annotations

from datetime import datetime, timezone

import pytest

from api.bitcoin_client import BTCClient
from bl.bitcoin_service import BTCService
from utils.file_handler import FileHandler


@pytest.mark.live_api
@pytest.mark.timeout(20)
@pytest.mark.testcase(
    title="Service persists multiple live records through the real file handler",
    action="Collect two live BTC records at different timestamps and save them through the real FileHandler implementation.",
    expected_result="The persisted JSON should load back as two BTCPriceRecord objects with positive prices.",
)
def test_service_persists_multiple_live_records_with_the_real_file_handler(temp_dir, live_btc_payload) -> None:
    file_handler = FileHandler(output_file=temp_dir / "btc_prices.json")
    first_scheduled_at = datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc)
    second_scheduled_at = datetime(2026, 4, 22, 10, 1, 0, tzinfo=timezone.utc)
    collected_at = datetime(2026, 4, 22, 10, 1, 5, tzinfo=timezone.utc)
    service = BTCService(
        client=BTCClient(max_retries=2, retry_delay_seconds=1),
        file_handler=file_handler,
        now_provider=lambda: collected_at,
    )

    first_record = service.collect_single_record(scheduled_at=first_scheduled_at)
    service.save_record(first_record)
    second_record = service.collect_single_record(scheduled_at=second_scheduled_at)
    service.save_record(second_record)

    loaded_records = file_handler.load_records()

    assert len(loaded_records) == 2
    assert loaded_records[0].scheduled_at == first_scheduled_at
    assert loaded_records[1].scheduled_at == second_scheduled_at
    assert loaded_records[0].price_usd > 0
    assert loaded_records[1].price_usd > 0
