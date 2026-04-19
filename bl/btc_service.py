from api.btc_client import BTCClient
from utils.logger import get_logger


class BTCService:
    def __init__(self) -> None:
        self.client = BTCClient()
        self.logger = get_logger(self.__class__.__name__)

    def fetch_current_price(self) -> float:
        self.logger.info("Fetching current BTC price from API")
        price = self.client.get_current_price()
        self.logger.info(f"Fetched BTC price: {price} USD")
        return price