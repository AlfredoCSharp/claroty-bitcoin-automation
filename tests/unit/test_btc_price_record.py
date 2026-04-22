from __future__ import annotations

from datetime import datetime, timezone

import pytest

from models.btc_price_record import BTCPriceRecord, BTCPriceRecordValidationError


@pytest.mark.testcase(
    title="Domain model builds a validated record from API payload data",
    action="Create a BTCPriceRecord from a Coinbase-style payload containing a valid amount and a fixed timestamp.",
    expected_result="The resulting domain object should preserve the timestamp and convert the amount into a float price in USD.",
)
def test_domain_record_builds_from_api_payload_with_valid_amount() -> None:
    timestamp = datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc)

    record = BTCPriceRecord.from_api_payload(
        {"data": {"amount": "50000.12"}},
        timestamp=timestamp,
    )

    assert record.timestamp == timestamp
    assert record.price_usd == 50000.12


@pytest.mark.testcase(
    title="Domain model serializes records to JSON-friendly dictionaries",
    action="Convert a BTCPriceRecord instance into a plain dictionary using to_dict().",
    expected_result="The serialized payload should contain an ISO 8601 timestamp string and the original numeric price.",
)
def test_domain_record_serializes_to_dict_with_iso_timestamp() -> None:
    record = BTCPriceRecord(
        timestamp=datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        price_usd=50000.12,
    )

    assert record.to_dict() == {
        "timestamp": "2026-04-22T10:00:00+00:00",
        "scheduled_at": "2026-04-22T10:00:00+00:00",
        "collected_at": "2026-04-22T10:00:00+00:00",
        "price_usd": 50000.12,
    }


@pytest.mark.testcase(
    title="Domain model restores records from persisted dictionary data",
    action="Create a BTCPriceRecord from a dictionary that contains an ISO timestamp string and a stored price.",
    expected_result="The restored record should parse the timestamp correctly and keep the stored price value.",
)
def test_domain_record_restores_from_dict_with_iso_timestamp_string() -> None:
    record = BTCPriceRecord.from_dict(
        {"timestamp": "2026-04-22T10:00:00+00:00", "price_usd": 50000.12}
    )

    assert record.timestamp == datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc)
    assert record.scheduled_at == datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc)
    assert record.collected_at == datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc)
    assert record.price_usd == 50000.12


@pytest.mark.testcase(
    title="Domain model stores both scheduled and collected timestamps",
    action="Instantiate a BTCPriceRecord with different scheduled_at and collected_at values.",
    expected_result="The record should preserve both timestamps while keeping timestamp as a backward-compatible alias to scheduled_at.",
)
def test_domain_record_preserves_scheduled_and_collected_timestamps() -> None:
    scheduled_at = datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc)
    collected_at = datetime(2026, 4, 22, 10, 0, 1, tzinfo=timezone.utc)

    record = BTCPriceRecord(
        scheduled_at=scheduled_at,
        collected_at=collected_at,
        price_usd=50000.12,
    )

    assert record.timestamp == scheduled_at
    assert record.scheduled_at == scheduled_at
    assert record.collected_at == collected_at


@pytest.mark.testcase(
    title="Domain model rejects timestamps without timezone information",
    action="Instantiate a BTCPriceRecord with a naive datetime that has no timezone attached.",
    expected_result="The model should raise BTCPriceRecordValidationError indicating timezone-aware timestamps are required.",
)
def test_domain_record_rejects_naive_timestamps_without_timezone() -> None:
    with pytest.raises(BTCPriceRecordValidationError, match="timezone"):
        BTCPriceRecord(timestamp=datetime(2026, 4, 22, 10, 0, 0), price_usd=50000.0)


@pytest.mark.testcase(
    title="Domain model rejects non-positive BTC prices",
    action="Instantiate a BTCPriceRecord with a zero price value.",
    expected_result="The model should raise BTCPriceRecordValidationError because prices must be positive and finite.",
)
def test_domain_record_rejects_zero_or_non_positive_price_values() -> None:
    with pytest.raises(BTCPriceRecordValidationError, match="positive finite"):
        BTCPriceRecord(
            timestamp=datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
            price_usd=0,
        )


@pytest.mark.testcase(
    title="Domain model rejects API payloads that omit the BTC amount",
    action="Call BTCPriceRecord.from_api_payload() with a payload whose data object does not include an amount field.",
    expected_result="The model should raise BTCPriceRecordValidationError describing the missing BTC price amount.",
)
def test_domain_record_rejects_api_payloads_missing_amount_field() -> None:
    with pytest.raises(BTCPriceRecordValidationError, match="missing the BTC price amount"):
        BTCPriceRecord.from_api_payload(
            {"data": {}},
            timestamp=datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        )


@pytest.mark.testcase(
    title="Domain model rejects API payloads without a valid data object",
    action="Call BTCPriceRecord.from_api_payload() with a payload that does not contain the expected data object.",
    expected_result="The model should raise BTCPriceRecordValidationError indicating that a valid data object is missing.",
)
def test_domain_record_rejects_api_payloads_missing_data_object() -> None:
    with pytest.raises(BTCPriceRecordValidationError, match="missing a valid 'data' object"):
        BTCPriceRecord.from_api_payload(
            {},
            timestamp=datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        )


@pytest.mark.testcase(
    title="Domain model rejects non-numeric amount values from the API",
    action="Call BTCPriceRecord.from_api_payload() with an amount value that cannot be converted to a float.",
    expected_result="The model should raise BTCPriceRecordValidationError describing the invalid BTC price amount.",
)
def test_domain_record_rejects_non_numeric_amount_values_from_api_payload() -> None:
    with pytest.raises(BTCPriceRecordValidationError, match="invalid BTC price amount"):
        BTCPriceRecord.from_api_payload(
            {"data": {"amount": "abc"}},
            timestamp=datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        )


@pytest.mark.testcase(
    title="Domain model rejects persisted records with invalid timestamps",
    action="Call BTCPriceRecord.from_dict() with a malformed timestamp string.",
    expected_result="The model should raise BTCPriceRecordValidationError indicating the timestamp is invalid.",
)
def test_domain_record_rejects_invalid_timestamp_strings_from_dict_data() -> None:
    with pytest.raises(BTCPriceRecordValidationError, match="invalid timestamp"):
        BTCPriceRecord.from_dict({"timestamp": "bad", "price_usd": 50000.0})


@pytest.mark.testcase(
    title="Domain model rejects non-finite price values",
    action="Instantiate a BTCPriceRecord with a non-finite floating-point value such as NaN.",
    expected_result="The model should raise BTCPriceRecordValidationError because prices must be positive and finite.",
)
def test_domain_record_rejects_non_finite_price_values() -> None:
    with pytest.raises(BTCPriceRecordValidationError, match="positive finite"):
        BTCPriceRecord(
            timestamp=datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
            price_usd=float("nan"),
        )
