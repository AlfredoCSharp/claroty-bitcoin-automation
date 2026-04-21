from unittest.mock import Mock, patch

import pytest

from api.bitcoin_client import BTCClient


@patch("api.bitcoin_client.requests.get")
def test_get_current_price_returns_float(mock_get):
    mock_response = Mock()
    mock_response.json.return_value = {
        "data": {"amount": "50000.12"}
    }
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    client = BTCClient()
    price = client.get_current_price()

    assert isinstance(price, float)
    assert price == 50000.12


@patch("api.bitcoin_client.requests.get")
def test_get_current_price_calls_correct_url(mock_get):
    mock_response = Mock()
    mock_response.json.return_value = {
        "data": {"amount": "50000"}
    }
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    client = BTCClient()
    client.get_current_price()

    mock_get.assert_called_once_with(client.BASE_URL, timeout=10)


@patch("api.bitcoin_client.requests.get")
def test_get_current_price_raises_on_http_error(mock_get):
    mock_response = Mock()
    mock_response.raise_for_status.side_effect = Exception("HTTP error")
    mock_get.return_value = mock_response

    client = BTCClient()

    with pytest.raises(Exception):
        client.get_current_price()
