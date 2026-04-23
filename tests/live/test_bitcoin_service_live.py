from __future__ import annotations

from datetime import datetime, timezone
from unittest.mock import Mock

import pytest

from api.bitcoin_client import BTCClient
from bl.bitcoin_service import BTCService
from models.btc_price_record import BTCPriceRecord


@pytest.mark.live_api
@pytest.mark.timeout(20)
@pytest.mark.testcase(
    title="Service converts a live Coinbase payload into a BTC domain record",
    action="Run BTCService.collect_single_record() with the real API client and a fixed clock so the returned record can be validated deterministically.",
    expected_result="The service should return a BTCPriceRecord with the fixed timestamp and a positive price aligned with the live Coinbase amount.",
)
def test_service_collect_single_record_builds_domain_object_from_live_payload(live_btc_payload, report_payloads) -> None:
    fixed_now = datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc)
    file_handler = Mock()

    service = BTCService(
        client=BTCClient(max_retries=2, retry_delay_seconds=1),
        file_handler=file_handler,
        now_provider=lambda: fixed_now,
    )

    record = service.collect_single_record()
    report_payloads(
        request_json={"service_action": "collect_single_record"},
        response_json=record.to_dict(),
        note="LIVE: service collection uses the real Coinbase API with local persistence mocked out.",
    )

    assert isinstance(record, BTCPriceRecord)
    assert record.price_usd > 0
    assert abs(record.price_usd - float(live_btc_payload["data"]["amount"])) < 1000
    assert record.timestamp == fixed_now


@pytest.mark.live_api
@pytest.mark.timeout(20)
@pytest.mark.testcase(
    title="Service fetches the current BTC price as a float",
    action="Run BTCService.fetch_current_price() against the live API client.",
    expected_result="The service should return a positive float representing the current BTC spot price in USD.",
)
def test_service_fetch_current_price_returns_positive_float_from_live_api(live_btc_payload) -> None:
    service = BTCService(
        client=BTCClient(max_retries=2, retry_delay_seconds=1),
        file_handler=Mock(),
        now_provider=lambda: datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
    )

    assert service.fetch_current_price() > 0
