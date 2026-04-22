from __future__ import annotations

from datetime import datetime, timezone

import pytest

from models.btc_price_record import BTCPriceRecord, BTCPriceRecordValidationError


def test_record_rejects_missing_timezone() -> None:
    with pytest.raises(BTCPriceRecordValidationError, match="timezone"):
        BTCPriceRecord(timestamp=datetime(2026, 4, 22, 10, 0, 0), price_usd=50000.0)


def test_record_rejects_non_positive_price() -> None:
    with pytest.raises(BTCPriceRecordValidationError, match="positive finite"):
        BTCPriceRecord(timestamp=datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc), price_usd=0)


def test_record_from_api_payload_rejects_corrupted_amount() -> None:
    with pytest.raises(BTCPriceRecordValidationError, match="invalid BTC price amount"):
        BTCPriceRecord.from_api_payload(
            {"data": {"amount": "not-a-number"}},
            timestamp=datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        )
