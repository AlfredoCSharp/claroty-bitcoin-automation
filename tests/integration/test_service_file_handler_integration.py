from __future__ import annotations

from datetime import datetime, timezone

from bl.bitcoin_service import BTCService
from utils.file_handler import FileHandler


class FakeClient:
    def __init__(self, amounts: list[str]) -> None:
        self._amounts = iter(amounts)

    def get_spot_price_payload(self) -> dict[str, dict[str, str]]:
        return {"data": {"amount": next(self._amounts)}}


def test_btc_service_persists_records_with_real_file_handler(temp_dir) -> None:
    file_handler = FileHandler(output_file=temp_dir / "btc_prices.json")
    now_values = iter([
        datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        datetime(2026, 4, 22, 10, 1, 0, tzinfo=timezone.utc),
    ])
    service = BTCService(
        client=FakeClient(["50000.0", "50100.0"]),
        file_handler=file_handler,
        now_provider=lambda: next(now_values),
    )

    first_record = service.collect_single_record()
    service.save_record(first_record)
    second_record = service.collect_single_record()
    service.save_record(second_record)

    loaded_records = file_handler.load_records()

    assert len(loaded_records) == 2
    assert loaded_records[0].price_usd == 50000.0
    assert loaded_records[1].price_usd == 50100.0
