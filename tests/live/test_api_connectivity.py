from __future__ import annotations

import pytest

from api.btc_client import BTCClient


@pytest.mark.integration
@pytest.mark.live_api
@pytest.mark.timeout(20)
def test_live_coinbase_spot(live_btc_payload) -> None:
    data = live_btc_payload["data"]

    assert data["base"] == "BTC"
    assert data["currency"] == "USD"
    assert float(data["amount"]) > 0


@pytest.mark.integration
@pytest.mark.live_api
@pytest.mark.timeout(20)
def test_live_client_fetch() -> None:
    client = BTCClient(max_retries=2, retry_delay_seconds=1)

    try:
        payload = client.get_spot_price_payload()
    except Exception as exc:
        pytest.skip(f"Live Coinbase API is unavailable for this run: {exc}")

    assert isinstance(payload, dict)
    assert "data" in payload
    assert float(payload["data"]["amount"]) > 0
