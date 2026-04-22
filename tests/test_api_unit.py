from __future__ import annotations

from datetime import datetime, timezone
from unittest.mock import Mock

import pytest
import requests

from api.btc_client import BTCClient, BTCClientError
from models.btc_price_record import BTCPriceRecord, BTCPriceRecordValidationError


@pytest.mark.unit
def test_api_parsing_returns_valid_btc_record_from_coinbase_payload(sample_coinbase_payload) -> None:
    timestamp = datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc)

    record = BTCPriceRecord.from_api_payload(sample_coinbase_payload, timestamp=timestamp)

    assert record.timestamp == timestamp
    assert record.price_usd == 50000.12


@pytest.mark.unit
def test_api_parsing_raises_when_amount_is_missing() -> None:
    with pytest.raises(BTCPriceRecordValidationError, match="missing the BTC price amount"):
        BTCPriceRecord.from_api_payload(
            {"data": {"base": "BTC", "currency": "USD"}},
            timestamp=datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        )


@pytest.mark.unit
def test_api_parsing_raises_when_payload_shape_is_invalid() -> None:
    with pytest.raises(BTCPriceRecordValidationError, match="missing a valid 'data' object"):
        BTCPriceRecord.from_api_payload(
            {"unexpected": "payload"},
            timestamp=datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        )


@pytest.mark.unit
def test_api_client_raises_when_response_body_is_invalid_json() -> None:
    response = Mock()
    response.status_code = 200
    response.raise_for_status.return_value = None
    response.json.side_effect = ValueError("not json")
    session = Mock()
    session.get.return_value = response
    client = BTCClient(session=session, max_retries=1, retry_delay_seconds=0)

    with pytest.raises(BTCClientError, match="invalid JSON"):
        client.get_spot_price_payload()


@pytest.mark.unit
def test_api_client_raises_for_non_200_http_response() -> None:
    response = Mock()
    response.status_code = 500
    http_error = requests.HTTPError("server error")
    http_error.response = response
    response.raise_for_status.side_effect = http_error
    session = Mock()
    session.get.return_value = response
    client = BTCClient(session=session, max_retries=1, retry_delay_seconds=0)

    with pytest.raises(BTCClientError, match="Failed to call BTC API"):
        client.get_spot_price_payload()
