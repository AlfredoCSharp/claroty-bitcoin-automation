from __future__ import annotations

from datetime import datetime, timezone
from unittest.mock import Mock

import pytest

from api.btc_client import BTCClientError
from bl.btc_service import BTCService, BTCServiceError
from models.btc_price_record import BTCPriceRecord


@pytest.mark.unit
def test_collect_single_record_returns_domain_record_with_injected_timestamp(sample_coinbase_payload) -> None:
    client = Mock()
    client.get_spot_price_payload.return_value = sample_coinbase_payload
    fixed_now = datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc)
    service = BTCService(client=client, file_handler=Mock(), now_provider=lambda: fixed_now)

    record = service.collect_single_record()

    assert isinstance(record, BTCPriceRecord)
    assert record.timestamp == fixed_now
    assert record.price_usd == 50000.12


@pytest.mark.unit
def test_service_wraps_client_failures_during_collection() -> None:
    client = Mock()
    client.get_spot_price_payload.side_effect = BTCClientError("boom")
    service = BTCService(client=client, file_handler=Mock())

    with pytest.raises(BTCServiceError, match="Failed to collect BTC record"):
        service.collect_single_record()


@pytest.mark.unit
def test_service_save_record_delegates_to_persistence(sample_btc_record) -> None:
    file_handler = Mock()
    file_handler.append_record = Mock()
    service = BTCService(client=Mock(), file_handler=file_handler)

    service.save_record(sample_btc_record)

    file_handler.append_record.assert_called_once_with(sample_btc_record)
