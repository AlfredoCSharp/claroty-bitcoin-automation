from __future__ import annotations

from datetime import datetime
import logging
from unittest.mock import Mock, patch

import pytest
import requests

from api.bitcoin_client import BTCClient, BTCClientError


@pytest.mark.live_api
@pytest.mark.timeout(20)
@pytest.mark.testcase(
    title="API client returns the live Coinbase BTC spot payload",
    action="Call the Coinbase spot-price endpoint through BTCClient and capture the raw JSON response returned by the API layer.",
    expected_result="The client should return the Coinbase payload unchanged, including a USD currency code and a positive BTC amount.",
)
def test_api_client_returns_live_coinbase_payload_with_positive_usd_amount(live_btc_payload, report_payloads) -> None:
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
@pytest.mark.testcase(
    title="API client retries transport failures and logs the retry path",
    action="Simulate repeated request transport failures and run BTCClient with two retry attempts enabled.",
    expected_result="The client should raise BTCClientError after the final retry, log the connection failure, and log the retry delay message.",
)
def test_api_client_retries_transport_failures_and_logs_retry_details(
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
@pytest.mark.testcase(
    title="API client rejects invalid JSON returned by the endpoint",
    action="Mock a successful HTTP response whose JSON parser raises a ValueError and execute BTCClient.get_spot_price_payload().",
    expected_result="The client should wrap the parsing failure in BTCClientError and log that the API returned invalid JSON.",
)
def test_api_client_raises_error_when_response_body_is_not_valid_json(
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
@pytest.mark.testcase(
    title="API client rejects unexpected payload shapes from Coinbase",
    action="Mock a successful HTTP response that returns a list instead of the expected dictionary payload.",
    expected_result="The client should raise BTCClientError and log that the payload type is unexpected.",
)
def test_api_client_raises_error_when_coinbase_payload_type_is_unexpected(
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
@pytest.mark.testcase(
    title="API client retries once and succeeds on the next attempt",
    action="Mock one transient request failure followed by a valid response and run the client with a three-second retry delay.",
    expected_result="The client should sleep once, retry the request, return the successful payload, and log both the retry and success messages.",
)
def test_api_client_retries_once_then_returns_the_successful_payload(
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
@pytest.mark.testcase(
    title="API client retries rate-limited responses and preserves the final trace",
    action="Simulate an HTTP 429 rate-limit error followed by a successful API response using an injected session object.",
    expected_result="The client should retry once, sleep for the configured delay, return the recovered payload, and store a successful last request trace.",
)
def test_api_client_retries_rate_limited_requests_and_returns_recovered_payload(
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
@pytest.mark.testcase(
    title="API client does not retry non-retryable 404 errors",
    action="Simulate a 404 HTTP error from the session layer and run the API client with multiple retries configured.",
    expected_result="The client should fail immediately with BTCClientError, avoid sleeping, and log that the error is non-retryable.",
)
def test_api_client_does_not_retry_not_found_errors(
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
@pytest.mark.testcase(
    title="API client exhausts retries on repeated server errors",
    action="Simulate repeated HTTP 503 server errors so every retry attempt fails.",
    expected_result="The client should sleep once, raise BTCClientError after the final attempt, and retain the last failed request trace with status code 503.",
)
def test_api_client_exhausts_retries_when_server_errors_persist() -> None:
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
