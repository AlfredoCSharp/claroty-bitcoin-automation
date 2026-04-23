from __future__ import annotations

from datetime import datetime

import pytest

from api.bitcoin_client import BTCClient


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
        note="LIVE: API client should return the Coinbase payload unchanged from the API layer.",
    )

    assert isinstance(payload, dict)
    assert payload["data"]["currency"] == "USD"
    assert float(payload["data"]["amount"]) > 0
