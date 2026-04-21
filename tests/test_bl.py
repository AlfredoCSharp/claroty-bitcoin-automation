from datetime import datetime
from unittest.mock import Mock, patch

from bl.bitcoin_service import BTCService


@patch("bl.bitcoin_service.BTCClient")
@patch("bl.bitcoin_service.FileHandler")
def test_collect_single_record_creates_expected_record(mock_file_handler, mock_btc_client):
    mock_client_instance = mock_btc_client.return_value
    mock_client_instance.get_current_price.return_value = 60000.5

    service = BTCService()
    record = service.collect_single_record()

    assert "timestamp" in record
    assert "price_usd" in record
    assert record["price_usd"] == 60000.5
    parsed_timestamp = datetime.fromisoformat(record["timestamp"])
    assert parsed_timestamp.tzinfo is not None


@patch("bl.bitcoin_service.BTCClient")
@patch("bl.bitcoin_service.FileHandler")
def test_service_uses_custom_output_file(mock_file_handler, mock_btc_client):
    BTCService(output_file="btc_prices_2026-04-21_10-30-00.json")

    mock_file_handler.assert_called_once_with(
        output_file="btc_prices_2026-04-21_10-30-00.json"
    )


@patch("bl.bitcoin_service.BTCClient")
@patch("bl.bitcoin_service.FileHandler")
def test_save_record_appends_new_record(mock_file_handler, mock_btc_client):
    mock_file_handler_instance = mock_file_handler.return_value
    mock_file_handler_instance.load_records.return_value = [
        {"timestamp": "2026-04-19T10:00:00+03:00", "price_usd": 50000.0}
    ]

    service = BTCService()
    new_record = {"timestamp": "2026-04-19T10:01:00+03:00", "price_usd": 51000.0}
    service.save_record(new_record)

    mock_file_handler_instance.save_records.assert_called_once()
    saved_records = mock_file_handler_instance.save_records.call_args[0][0]

    assert len(saved_records) == 2
    assert saved_records[-1] == new_record


@patch("bl.bitcoin_service.BTCClient")
@patch("bl.bitcoin_service.FileHandler")
def test_fetch_current_price_returns_client_value(mock_file_handler, mock_btc_client):
    mock_client_instance = mock_btc_client.return_value
    mock_client_instance.get_current_price.return_value = 12345.67

    service = BTCService()
    price = service.fetch_current_price()

    assert price == 12345.67
