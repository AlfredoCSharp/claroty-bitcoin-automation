import requests


class BTCClient:
    BASE_URL = "https://api.coinbase.com/v2/prices/BTC-USD/spot"

    def get_current_price(self) -> float:
        try:
            response = requests.get(self.BASE_URL, timeout=10)
            response.raise_for_status()
            data = response.json()
            return float(data["data"]["amount"])
        except (requests.RequestException, KeyError, ValueError) as e:
            raise RuntimeError(f"Failed to fetch BTC price: {e}")