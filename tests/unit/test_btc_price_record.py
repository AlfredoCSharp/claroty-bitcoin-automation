from __future__ import annotations

from datetime import datetime, timezone

import pytest

from models.btc_price_record import BTCPriceRecord, BTCPriceRecordValidationError


def test_from_api_payload_builds_valid_domain_record() -> None:
    timestamp = datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc)

    record = BTCPriceRecord.from_api_payload(
        {"data": {"amount": "50000.12"}},
        timestamp=timestamp,
    )

    assert record.timestamp == timestamp
    assert record.price_usd == 50000.12


def test_to_dict_serializes_iso_timestamp() -> None:
    record = BTCPriceRecord(
        timestamp=datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        price_usd=50000.12,
    )

    assert record.to_dict() == {
        "timestamp": "2026-04-22T10:00:00+00:00",
        "price_usd": 50000.12,
    }


def test_from_dict_parses_iso_timestamp_string() -> None:
    record = BTCPriceRecord.from_dict(
        {"timestamp": "2026-04-22T10:00:00+00:00", "price_usd": 50000.12}
    )

    assert record.timestamp == datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc)
    assert record.price_usd == 50000.12


def test_record_rejects_missing_timezone() -> None:
    with pytest.raises(BTCPriceRecordValidationError, match="timezone"):
        BTCPriceRecord(timestamp=datetime(2026, 4, 22, 10, 0, 0), price_usd=50000.0)


def test_record_rejects_non_positive_price() -> None:
    with pytest.raises(BTCPriceRecordValidationError, match="positive finite"):
        BTCPriceRecord(
            timestamp=datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
            price_usd=0,
        )


def test_from_api_payload_rejects_missing_amount() -> None:
    with pytest.raises(BTCPriceRecordValidationError, match="missing the BTC price amount"):
        BTCPriceRecord.from_api_payload(
            {"data": {}},
            timestamp=datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        )


def test_from_api_payload_rejects_missing_data_object() -> None:
    with pytest.raises(BTCPriceRecordValidationError, match="missing a valid 'data' object"):
        BTCPriceRecord.from_api_payload(
            {},
            timestamp=datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        )


def test_from_api_payload_rejects_non_numeric_amount() -> None:
    with pytest.raises(BTCPriceRecordValidationError, match="invalid BTC price amount"):
        BTCPriceRecord.from_api_payload(
            {"data": {"amount": "abc"}},
            timestamp=datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        )


def test_from_dict_rejects_invalid_timestamp() -> None:
    with pytest.raises(BTCPriceRecordValidationError, match="invalid timestamp"):
        BTCPriceRecord.from_dict({"timestamp": "bad", "price_usd": 50000.0})


def test_record_rejects_non_finite_price() -> None:
    with pytest.raises(BTCPriceRecordValidationError, match="positive finite"):
        BTCPriceRecord(
            timestamp=datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
            price_usd=float("nan"),
        )
