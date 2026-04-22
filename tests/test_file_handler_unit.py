from __future__ import annotations

import json
from datetime import datetime, timezone

import pytest

from models.btc_price_record import BTCPriceRecord
from utils.file_handler import FileHandler, FileHandlerError


@pytest.mark.unit
def test_file_handler_creates_output_file_and_round_trips_records(temp_dir) -> None:
    output_path = temp_dir / "btc_prices.json"
    handler = FileHandler(output_file=output_path)
    record = BTCPriceRecord(
        timestamp=datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        price_usd=50000.12,
    )

    handler.save_records([record])
    loaded_records = handler.load_records()

    assert output_path.exists()
    assert loaded_records == [record]


@pytest.mark.unit
def test_file_handler_appends_records_without_overwriting_previous_values(temp_dir) -> None:
    output_path = temp_dir / "btc_prices.json"
    handler = FileHandler(output_file=output_path)
    first = BTCPriceRecord(
        timestamp=datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        price_usd=50000.12,
    )
    second = BTCPriceRecord(
        timestamp=datetime(2026, 4, 22, 10, 1, 0, tzinfo=timezone.utc),
        price_usd=50010.12,
    )

    handler.save_records([first])
    records = handler.load_records()
    records.append(second)
    handler.save_records(records)

    persisted_payload = json.loads(output_path.read_text(encoding="utf-8"))
    assert len(persisted_payload) == 2
    assert persisted_payload[0]["price_usd"] == first.price_usd
    assert persisted_payload[1]["price_usd"] == second.price_usd


@pytest.mark.unit
def test_file_handler_raises_for_invalid_json(temp_dir) -> None:
    output_path = temp_dir / "btc_prices.json"
    output_path.write_text("{not-valid-json", encoding="utf-8")
    handler = FileHandler(output_file=output_path)

    with pytest.raises(FileHandlerError, match="invalid JSON"):
        handler.load_records()
