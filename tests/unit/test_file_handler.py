from __future__ import annotations

import json
import logging
from datetime import datetime, timedelta, timezone

import pytest

from models.btc_price_record import BTCPriceRecord
from utils.file_handler import FileHandler, FileHandlerError, build_output_filename


@pytest.mark.testcase(
    title="File handler builds output filenames from timestamp components",
    action="Generate an output filename using a timezone-aware timestamp.",
    expected_result="The filename should embed the date and time in the expected `btc_prices_YYYY-MM-DD_HH-MM-SS.json` format.",
)
def test_file_handler_build_output_filename_uses_timestamp_date_and_time() -> None:
    timestamp = datetime(2026, 4, 21, 10, 30, 45, tzinfo=timezone(timedelta(hours=3)))

    filename = build_output_filename(timestamp)

    assert filename == "btc_prices_2026-04-21_10-30-45.json"


@pytest.mark.testcase(
    title="File handler returns an empty list when no JSON file exists yet",
    action="Load BTC records from a path that has not been created.",
    expected_result="The file handler should return an empty list instead of failing.",
)
def test_file_handler_load_records_returns_empty_list_for_missing_file(temp_dir) -> None:
    file_path = temp_dir / "test_btc_prices.json"
    handler = FileHandler(output_file=file_path)

    assert handler.load_records() == []


@pytest.mark.testcase(
    title="File handler round-trips domain records through JSON storage",
    action="Save multiple BTCPriceRecord objects to disk and then load them back from the same file.",
    expected_result="The loaded records should match the original domain objects exactly.",
)
def test_file_handler_save_and_load_round_trip_preserves_domain_records(temp_dir) -> None:
    file_path = temp_dir / "test_btc_prices.json"
    handler = FileHandler(output_file=file_path)
    records = [
        BTCPriceRecord(timestamp=datetime(2026, 4, 19, 10, 0, tzinfo=timezone.utc), price_usd=50000.0),
        BTCPriceRecord(timestamp=datetime(2026, 4, 19, 10, 1, tzinfo=timezone.utc), price_usd=51000.0),
    ]

    handler.save_records(records)

    assert handler.load_records() == records


@pytest.mark.testcase(
    title="File handler returns the highest stored BTC price",
    action="Persist several BTCPriceRecord objects with different price values and query get_max_price().",
    expected_result="The file handler should return the maximum price recorded in the stored dataset.",
)
def test_file_handler_get_max_price_returns_the_highest_saved_value(temp_dir) -> None:
    handler = FileHandler(output_file=temp_dir / "test_btc_prices.json")
    handler.save_records([
        BTCPriceRecord(timestamp=datetime(2026, 4, 19, 10, 0, tzinfo=timezone.utc), price_usd=50000.0),
        BTCPriceRecord(timestamp=datetime(2026, 4, 19, 10, 1, tzinfo=timezone.utc), price_usd=54000.0),
        BTCPriceRecord(timestamp=datetime(2026, 4, 19, 10, 2, tzinfo=timezone.utc), price_usd=53000.0),
    ])

    assert handler.get_max_price() == 54000.0


@pytest.mark.testcase(
    title="File handler raises a clear error for corrupted JSON files",
    action="Write malformed JSON into the output file and then call FileHandler.load_records().",
    expected_result="The file handler should raise FileHandlerError and log that the output file contains invalid JSON.",
)
def test_file_handler_load_records_raises_error_for_corrupted_json(
    temp_dir,
    caplog: pytest.LogCaptureFixture,
    attach_caplog,
) -> None:
    file_path = temp_dir / "corrupted.json"
    file_path.write_text("{not-json", encoding="utf-8")
    attach_caplog("btc_app.FileHandler", logging.ERROR)

    handler = FileHandler(output_file=file_path)

    with pytest.raises(FileHandlerError, match="invalid JSON"):
        handler.load_records()

    assert any(
        record.levelname == "ERROR"
        and "Output file contains invalid JSON" in record.message
        and str(file_path) in record.message
        for record in caplog.records
    )


@pytest.mark.testcase(
    title="File handler raises a clear error for invalid record shapes",
    action="Write JSON containing an invalid BTC record shape and then call FileHandler.load_records().",
    expected_result="The file handler should raise FileHandlerError and log that the stored BTC record data is invalid.",
)
def test_file_handler_load_records_raises_error_for_invalid_record_shape(
    temp_dir,
    caplog: pytest.LogCaptureFixture,
    attach_caplog,
) -> None:
    file_path = temp_dir / "invalid.json"
    file_path.write_text(json.dumps([{"timestamp": "bad", "price_usd": 50000.0}]), encoding="utf-8")
    attach_caplog("btc_app.FileHandler", logging.ERROR)

    handler = FileHandler(output_file=file_path)

    with pytest.raises(FileHandlerError, match="invalid BTC record data"):
        handler.load_records()

    assert any(
        record.levelname == "ERROR" and "Output JSON contains invalid BTC record data" in record.message
        for record in caplog.records
    )


@pytest.mark.testcase(
    title="File handler rejects non-domain objects during save",
    action="Attempt to save a plain dictionary instead of BTCPriceRecord objects.",
    expected_result="The file handler should raise TypeError indicating that BTCPriceRecord instances are required.",
)
def test_file_handler_save_records_rejects_non_domain_objects(temp_dir) -> None:
    handler = FileHandler(output_file=temp_dir / "test_btc_prices.json")

    with pytest.raises(TypeError, match="BTCPriceRecord"):
        handler.save_records([{"timestamp": "2026-04-19T10:00:00+00:00", "price_usd": 50000.0}])  # type: ignore[list-item]
