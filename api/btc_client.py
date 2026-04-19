import requests


class BTCClient:
    BASE_URL = "https://api.coinbase.com/v2/prices/BTC-USD/spot"

    def get_current_price(self) -> float:
        response = requests.get(self.BASE_URL, timeout=10)
        response.raise_for_status()

        data = response.json()
        return float(data["data"]["amount"])