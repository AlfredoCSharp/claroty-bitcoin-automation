from __future__ import annotations

import logging
from datetime import datetime, timezone
from unittest.mock import Mock

import pytest

from api.bitcoin_client import BTCClient
from api.bitcoin_client import BTCClientError
from bl.bitcoin_service import BTCService, BTCServiceError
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


@pytest.mark.testcase(
    title="Service appends a newly collected record to existing stored data",
    action="Load one existing BTCPriceRecord from the file handler mock and save a second valid BTCPriceRecord through BTCService.save_record().",
    expected_result="The service should persist both records in order and call save_records() exactly once.",
)
def test_service_save_record_appends_a_new_domain_record_to_existing_history() -> None:
    existing_record = BTCPriceRecord(
        timestamp=datetime(2026, 4, 19, 10, 0, 0, tzinfo=timezone.utc),
        price_usd=50000.0,
    )
    new_record = BTCPriceRecord(
        timestamp=datetime(2026, 4, 19, 10, 1, 0, tzinfo=timezone.utc),
        price_usd=51000.0,
    )
    file_handler = Mock()
    file_handler.load_records.return_value = [existing_record]

    service = BTCService(client=Mock(), file_handler=file_handler)
    service.save_record(new_record)

    file_handler.save_records.assert_called_once()
    saved_records = file_handler.save_records.call_args.args[0]
    assert saved_records == [existing_record, new_record]


@pytest.mark.testcase(
    title="Service rejects non-domain objects during persistence",
    action="Pass a plain dictionary into BTCService.save_record() instead of a BTCPriceRecord instance.",
    expected_result="The service should raise a TypeError that clearly states a BTCPriceRecord is required.",
)
def test_service_save_record_rejects_non_domain_objects() -> None:
    service = BTCService(client=Mock(), file_handler=Mock())

    with pytest.raises(TypeError, match="BTCPriceRecord"):
        service.save_record({"timestamp": "2026-04-19T10:01:00+00:00", "price_usd": 51000.0})  # type: ignore[arg-type]


@pytest.mark.mock_data
@pytest.mark.testcase(
    title="Service wraps client failures while collecting a record",
    action="Force BTCClient.get_spot_price_payload() to raise BTCClientError and call BTCService.collect_single_record().",
    expected_result="The service should log the collection attempt and raise BTCServiceError with the wrapped failure context.",
)
def test_service_collect_single_record_wraps_client_errors_and_logs_context(
    caplog: pytest.LogCaptureFixture,
    attach_caplog,
) -> None:
    client = Mock()
    client.get_spot_price_payload.side_effect = BTCClientError("request failed")
    attach_caplog("btc_app.BTCService", logging.INFO)

    service = BTCService(client=client, file_handler=Mock())

    with pytest.raises(BTCServiceError, match="Failed to collect BTC record"):
        service.collect_single_record()

    assert any("Collecting a single BTC price record" in record.message for record in caplog.records)
