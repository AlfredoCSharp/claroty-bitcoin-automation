# Test Report: tests/live/test_api_client_live.py::test_live_client_payload

- Test Type: live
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
        "amount": "76667.195",
        "base": "BTC",
        "currency": "USD"
    }
}
```