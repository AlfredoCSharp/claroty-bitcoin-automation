# Test Report: tests/unit/test_api_client.py::test_api_client_returns_live_coinbase_payload_with_positive_usd_amount

- Test Type: unit
- Outcome: passed

## Actions
Call the Coinbase spot-price endpoint through BTCClient and capture the raw JSON response returned by the API layer.

## Expected Result
The client should return the Coinbase payload unchanged, including a USD currency code and a positive BTC amount.

## Actual Result
PASS: Verified expected result. The client should return the Coinbase payload unchanged, including a USD currency code and a positive BTC amount. Attached response data or generated artifacts are available for review.

## Application Logs
```text
No application logs were emitted during this test.
```

## Request JSON
```json
{
    "timeout": 10,
    "url": "https://api.coinbase.com/v2/prices/BTC-USD/spot"
}
```

## Response JSON
```json
{
    "data": {
        "amount": "78318.055",
        "base": "BTC",
        "currency": "USD"
    }
}
```