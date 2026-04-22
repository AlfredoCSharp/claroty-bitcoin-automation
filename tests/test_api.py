from __future__ import annotations

from unittest.mock import Mock, patch

import pytest
import requests

from api.bitcoin_client import BTCClient, BTCClientError


@patch("api.bitcoin_client.requests.get")
def test_get_spot_price_payload_returns_raw_json(mock_get: Mock, report_payloads) -> None:
    response_payload = {"data": {"amount": "50000.12", "currency": "USD"}}
    mock_response = Mock()
    mock_response.json.return_value = response_payload
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    client = BTCClient()
    payload = client.get_spot_price_payload()

    report_payloads(
        request_json={"url": client.base_url, "timeout": client.timeout_seconds},
        response_json=payload,
        note="Valid Coinbase payload should be returned unchanged from the API layer.",
    )

    assert payload == response_payload
    mock_get.assert_called_once_with(client.base_url, timeout=client.timeout_seconds)


@patch("api.bitcoin_client.requests.get")
def test_get_spot_price_payload_raises_on_http_error(mock_get: Mock) -> None:
    mock_get.side_effect = requests.RequestException("connection failed")

    client = BTCClient()

    with pytest.raises(BTCClientError, match="Failed to call BTC API"):
        client.get_spot_price_payload()


@patch("api.bitcoin_client.requests.get")
def test_get_spot_price_payload_raises_on_invalid_json(mock_get: Mock) -> None:
    mock_response = Mock()
    mock_response.raise_for_status.return_value = None
    mock_response.json.side_effect = ValueError("not json")
    mock_get.return_value = mock_response

    client = BTCClient()

    with pytest.raises(BTCClientError, match="invalid JSON"):
        client.get_spot_price_payload()


@patch("api.bitcoin_client.requests.get")
def test_get_spot_price_payload_raises_on_unexpected_payload_type(mock_get: Mock) -> None:
    mock_response = Mock()
    mock_response.raise_for_status.return_value = None
    mock_response.json.return_value = ["unexpected"]
    mock_get.return_value = mock_response

    client = BTCClient()

    with pytest.raises(BTCClientError, match="unexpected payload type"):
        client.get_spot_price_payload()
