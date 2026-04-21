from datetime import datetime

from api.bitcoin_client import BTCClient
from utils.file_handler import FileHandler
from utils.logger import get_logger


class BTCService:
    def __init__(self, output_file: str = "btc_prices.json") -> None:
        self.client = BTCClient()
        self.file_handler = FileHandler(output_file=output_file)
        self.logger = get_logger(self.__class__.__name__)

    def fetch_current_price(self) -> float:
        self.logger.info("Fetching current BTC price from API")
        price = self.client.get_current_price()
        self.logger.info(f"Fetched BTC price: {price} USD")
        return price

    def collect_single_record(self) -> dict:
        price = self.fetch_current_price()
        record = {
            "timestamp": datetime.now().astimezone().isoformat(timespec="seconds"),
            "price_usd": price
        }
        self.logger.info(f"Created record: {record}")
        return record

    def save_record(self, record: dict) -> None:
        records = self.file_handler.load_records()
        records.append(record)
        self.file_handler.save_records(records)
        self.logger.info("Record saved to JSON file")
