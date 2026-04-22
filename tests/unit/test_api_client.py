from __future__ import annotations

import logging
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
        note="API client should return the raw JSON payload without applying business logic.",
    )

    assert payload == response_payload
    mock_get.assert_called_once_with(client.base_url, timeout=client.timeout_seconds)


@patch("api.bitcoin_client.requests.get")
def test_get_spot_price_payload_retries_and_logs_http_error(
    mock_get: Mock,
    caplog: pytest.LogCaptureFixture,
    attach_caplog,
) -> None:
    mock_get.side_effect = requests.RequestException("connection failed")
    attach_caplog("btc_app.BTCClient", logging.INFO)

    client = BTCClient(max_retries=2, retry_delay_seconds=0)

    with pytest.raises(BTCClientError, match="Failed to call BTC API"):
        client.get_spot_price_payload()

    assert mock_get.call_count == 2
    assert any(
        record.levelname == "ERROR" and "connection failed" in record.message
        for record in caplog.records
    )
    assert any(
        record.levelname == "WARNING" and "Retrying BTC API request in 0 seconds" in record.message
        for record in caplog.records
    )


@patch("api.bitcoin_client.requests.get")
def test_get_spot_price_payload_raises_on_invalid_json(
    mock_get: Mock,
    caplog: pytest.LogCaptureFixture,
    attach_caplog,
) -> None:
    mock_response = Mock()
    mock_response.raise_for_status.return_value = None
    mock_response.json.side_effect = ValueError("not json")
    mock_get.return_value = mock_response
    attach_caplog("btc_app.BTCClient", logging.INFO)

    client = BTCClient(max_retries=2, retry_delay_seconds=0)

    with pytest.raises(BTCClientError, match="invalid JSON"):
        client.get_spot_price_payload()

    assert any("invalid JSON" in record.message for record in caplog.records)


@patch("api.bitcoin_client.requests.get")
def test_get_spot_price_payload_raises_on_unexpected_payload_type(
    mock_get: Mock,
    caplog: pytest.LogCaptureFixture,
    attach_caplog,
) -> None:
    mock_response = Mock()
    mock_response.raise_for_status.return_value = None
    mock_response.json.return_value = ["unexpected"]
    mock_get.return_value = mock_response
    attach_caplog("btc_app.BTCClient", logging.INFO)

    client = BTCClient(max_retries=2, retry_delay_seconds=0)

    with pytest.raises(BTCClientError, match="unexpected payload type"):
        client.get_spot_price_payload()

    assert any("unexpected payload type" in record.message for record in caplog.records)


@patch("api.bitcoin_client.requests.get")
def test_get_spot_price_payload_retries_then_succeeds(
    mock_get: Mock,
    caplog: pytest.LogCaptureFixture,
    attach_caplog,
) -> None:
    failing_call = requests.RequestException("temporary error")
    successful_response = Mock()
    successful_response.raise_for_status.return_value = None
    successful_response.json.return_value = {"data": {"amount": "50000.12"}}
    mock_get.side_effect = [failing_call, successful_response]
    sleep = Mock()
    attach_caplog("btc_app.BTCClient", logging.INFO)

    client = BTCClient(max_retries=2, retry_delay_seconds=3, sleep_func=sleep)

    payload = client.get_spot_price_payload()

    assert payload == {"data": {"amount": "50000.12"}}
    assert mock_get.call_count == 2
    sleep.assert_called_once_with(3)
    assert any(
        record.levelname == "WARNING" and "Retrying BTC API request in 3 seconds" in record.message
        for record in caplog.records
    )
    assert any(
        record.levelname == "INFO" and "Received BTC API response successfully" in record.message
        for record in caplog.records
    )
