from __future__ import annotations

from datetime import datetime, timezone

import pytest

from bl.bitcoin_service import BTCService
from models.btc_price_record import BTCPriceRecord
from utils.file_handler import FileHandler


class SequentialClient:
    def __init__(self, amounts: list[str]) -> None:
        self._amounts = list(amounts)

    def get_spot_price_payload(self) -> dict[str, dict[str, str]]:
        amount = self._amounts.pop(0)
        return {"data": {"amount": amount, "base": "BTC", "currency": "USD"}}


@pytest.mark.integration
def test_service_persists_multiple_records_with_real_file_handler(temp_dir) -> None:
    json_path = temp_dir / "btc_prices.json"
    file_handler = FileHandler(output_file=json_path)
    service = BTCService(
        client=SequentialClient(["50000.00", "50025.50"]),
        file_handler=file_handler,
        now_provider=lambda: datetime(2026, 4, 26, 10, 0, 0, tzinfo=timezone.utc),
    )

    first_record = service.collect_single_record(
        scheduled_at=datetime(2026, 4, 26, 10, 0, 0, tzinfo=timezone.utc),
        collected_at=datetime(2026, 4, 26, 10, 0, 1, tzinfo=timezone.utc),
    )
    second_record = service.collect_single_record(
        scheduled_at=datetime(2026, 4, 26, 10, 1, 0, tzinfo=timezone.utc),
        collected_at=datetime(2026, 4, 26, 10, 1, 1, tzinfo=timezone.utc),
    )

    service.save_record(first_record)
    service.save_record(second_record)

    loaded_records = file_handler.load_records()
    assert loaded_records == [first_record, second_record]

