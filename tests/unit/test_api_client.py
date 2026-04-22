from __future__ import annotations

from datetime import datetime
import logging
from unittest.mock import Mock, patch

import pytest
import requests

from api.bitcoin_client import BTCClient, BTCClientError


@pytest.mark.live_api
def test_get_spot_price_payload_returns_live_raw_json(live_btc_payload, report_payloads) -> None:
    client = BTCClient(max_retries=2, retry_delay_seconds=1)
    payload = live_btc_payload
    request_timestamp = datetime.now().astimezone()

    report_payloads(
        request_json={"url": client.base_url, "timeout": client.timeout_seconds},
        response_json=payload,
        request_timestamp=request_timestamp,
        note="API client should return the live Coinbase payload unchanged from the API layer.",
    )

    assert isinstance(payload, dict)
    assert payload["data"]["currency"] == "USD"
    assert float(payload["data"]["amount"]) > 0


@pytest.mark.mock_data
@patch("api.bitcoin_client.requests.get")
def test_get_spot_price_payload_retries_and_logs_http_error(
    mock_get: Mock,
    caplog: pytest.LogCaptureFixture,
    attach_caplog,
) -> None:
    mock_get.side_effect = requests.RequestException("connection failed")
    attach_caplog("btc_app.BTCClient", logging.INFO)

    client = BTCClient(max_retries=2, retry_delay_seconds=0, jitter_func=lambda: 0)

    with pytest.raises(BTCClientError, match="Failed to call BTC API"):
        client.get_spot_price_payload()

    assert mock_get.call_count == 2
    assert any(
        record.levelname == "ERROR" and "connection failed" in record.message
        for record in caplog.records
    )
    assert any(
        record.levelname == "WARNING" and "Retrying BTC API request in 0.00 seconds" in record.message
        for record in caplog.records
    )


@pytest.mark.mock_data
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

    client = BTCClient(max_retries=2, retry_delay_seconds=0, jitter_func=lambda: 0)

    with pytest.raises(BTCClientError, match="invalid JSON"):
        client.get_spot_price_payload()

    assert any("invalid JSON" in record.message for record in caplog.records)


@pytest.mark.mock_data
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

    client = BTCClient(max_retries=2, retry_delay_seconds=0, jitter_func=lambda: 0)

    with pytest.raises(BTCClientError, match="unexpected payload type"):
        client.get_spot_price_payload()

    assert any("unexpected payload type" in record.message for record in caplog.records)


@pytest.mark.mock_data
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

    client = BTCClient(max_retries=2, retry_delay_seconds=3, sleep_func=sleep, jitter_func=lambda: 0)

    payload = client.get_spot_price_payload()

    assert payload == {"data": {"amount": "50000.12"}}
    assert mock_get.call_count == 2
    sleep.assert_called_once_with(3.0)
    assert any(
        record.levelname == "WARNING" and "Retrying BTC API request in 3.00 seconds" in record.message
        for record in caplog.records
    )
    assert any(
        record.levelname == "INFO" and "Received BTC API response successfully" in record.message
        for record in caplog.records
    )


@pytest.mark.mock_data
def test_get_spot_price_payload_retries_on_rate_limit(
    caplog: pytest.LogCaptureFixture,
    attach_caplog,
) -> None:
    rate_limited_response = Mock(status_code=429)
    rate_limit_error = requests.HTTPError("rate limited")
    rate_limit_error.response = rate_limited_response
    successful_response = Mock(status_code=200)
    successful_response.raise_for_status.return_value = None
    successful_response.json.return_value = {"data": {"amount": "50010.0"}}
    session = Mock()
    session.get.side_effect = [rate_limit_error, successful_response]
    sleep = Mock()
    attach_caplog("btc_app.BTCClient", logging.INFO)

    client = BTCClient(
        max_retries=2,
        retry_delay_seconds=1,
        session=session,
        sleep_func=sleep,
        jitter_func=lambda: 0,
    )

    payload = client.get_spot_price_payload()

    assert payload["data"]["amount"] == "50010.0"
    sleep.assert_called_once_with(1.0)
    assert client.last_request_trace is not None
    assert client.last_request_trace.status_code == 200


@pytest.mark.mock_data
def test_get_spot_price_payload_does_not_retry_on_not_found(
    caplog: pytest.LogCaptureFixture,
    attach_caplog,
) -> None:
    not_found_response = Mock(status_code=404)
    not_found_error = requests.HTTPError("not found")
    not_found_error.response = not_found_response
    session = Mock()
    session.get.side_effect = not_found_error
    sleep = Mock()
    attach_caplog("btc_app.BTCClient", logging.INFO)

    client = BTCClient(
        max_retries=3,
        retry_delay_seconds=1,
        session=session,
        sleep_func=sleep,
        jitter_func=lambda: 0,
    )

    with pytest.raises(BTCClientError, match="Failed to call BTC API"):
        client.get_spot_price_payload()

    assert session.get.call_count == 1
    sleep.assert_not_called()
    assert any("non-retryable" in record.message for record in caplog.records)


@pytest.mark.mock_data
def test_get_spot_price_payload_retries_on_server_error_then_fails() -> None:
    service_unavailable_response = Mock(status_code=503)
    service_unavailable_error = requests.HTTPError("service unavailable")
    service_unavailable_error.response = service_unavailable_response
    session = Mock()
    session.get.side_effect = [service_unavailable_error, service_unavailable_error]
    sleep = Mock()

    client = BTCClient(
        max_retries=2,
        retry_delay_seconds=1,
        session=session,
        sleep_func=sleep,
        jitter_func=lambda: 0,
    )

    with pytest.raises(BTCClientError, match="Failed to call BTC API"):
        client.get_spot_price_payload()

    sleep.assert_called_once_with(1.0)
    assert client.last_request_trace is not None
    assert client.last_request_trace.status_code == 503
