from __future__ import annotations

import json
import logging
from datetime import datetime, timedelta, timezone

import pytest

from models.btc_price_record import BTCPriceRecord
from utils.file_handler import FileHandler, FileHandlerError, build_output_filename


def test_build_output_filename_uses_date_and_time() -> None:
    timestamp = datetime(2026, 4, 21, 10, 30, 45, tzinfo=timezone(timedelta(hours=3)))

    filename = build_output_filename(timestamp)

    assert filename == "btc_prices_2026-04-21_10-30-45.json"


def test_load_records_returns_empty_list_when_file_does_not_exist(temp_dir) -> None:
    file_path = temp_dir / "test_btc_prices.json"
    handler = FileHandler(output_file=file_path)

    records = handler.load_records()

    assert records == []


def test_save_and_load_records_round_trip_domain_objects(temp_dir) -> None:
    file_path = temp_dir / "test_btc_prices.json"
    handler = FileHandler(output_file=file_path)
    records = [
        BTCPriceRecord(timestamp=datetime(2026, 4, 19, 10, 0, tzinfo=timezone.utc), price_usd=50000.0),
        BTCPriceRecord(timestamp=datetime(2026, 4, 19, 10, 1, tzinfo=timezone.utc), price_usd=51000.0),
    ]

    handler.save_records(records)
    loaded_records = handler.load_records()

    assert loaded_records == records


def test_get_max_price_returns_zero_when_no_records(temp_dir) -> None:
    handler = FileHandler(output_file=temp_dir / "test_btc_prices.json")

    assert handler.get_max_price() == 0.0


def test_get_max_price_returns_highest_value(temp_dir) -> None:
    handler = FileHandler(output_file=temp_dir / "test_btc_prices.json")
    handler.save_records([
        BTCPriceRecord(timestamp=datetime(2026, 4, 19, 10, 0, tzinfo=timezone.utc), price_usd=50000.0),
        BTCPriceRecord(timestamp=datetime(2026, 4, 19, 10, 1, tzinfo=timezone.utc), price_usd=54000.0),
        BTCPriceRecord(timestamp=datetime(2026, 4, 19, 10, 2, tzinfo=timezone.utc), price_usd=53000.0),
    ])

    assert handler.get_max_price() == 54000.0


def test_load_records_raises_on_corrupted_json(
    temp_dir,
    caplog: pytest.LogCaptureFixture,
) -> None:
    file_path = temp_dir / "corrupted.json"
    file_path.write_text("{not-json", encoding="utf-8")
    caplog.set_level(logging.ERROR, logger="btc_app.FileHandler")

    handler = FileHandler(output_file=file_path)

    with pytest.raises(FileHandlerError, match="invalid JSON"):
        handler.load_records()

    assert any(
        record.levelname == "ERROR"
        and "Output file contains invalid JSON" in record.message
        and str(file_path) in record.message
        for record in caplog.records
    )


def test_load_records_raises_on_invalid_record_shape(
    temp_dir,
    caplog: pytest.LogCaptureFixture,
) -> None:
    file_path = temp_dir / "invalid.json"
    file_path.write_text(json.dumps([{"timestamp": "bad", "price_usd": 50000.0}]), encoding="utf-8")
    caplog.set_level(logging.ERROR, logger="btc_app.FileHandler")

    handler = FileHandler(output_file=file_path)

    with pytest.raises(FileHandlerError, match="invalid BTC record data"):
        handler.load_records()

    assert any(
        record.levelname == "ERROR" and "Output JSON contains invalid BTC record data" in record.message
        for record in caplog.records
    )


def test_save_records_rejects_non_domain_objects(temp_dir) -> None:
    handler = FileHandler(output_file=temp_dir / "test_btc_prices.json")

    with pytest.raises(TypeError, match="BTCPriceRecord"):
        handler.save_records([{"timestamp": "2026-04-19T10:00:00+00:00", "price_usd": 50000.0}])  # type: ignore[list-item]
