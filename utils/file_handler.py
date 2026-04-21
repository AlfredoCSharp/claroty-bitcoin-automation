import json
from datetime import datetime
from pathlib import Path
from typing import Any


def build_output_filename(timestamp: datetime | None = None) -> str:
    current_time = timestamp or datetime.now().astimezone()
    return f"btc_prices_{current_time.strftime('%Y-%m-%d_%H-%M-%S')}.json"


class FileHandler:
    def __init__(self, output_file: str = "btc_prices.json") -> None:
        self.output_path = Path(output_file)

    def load_records(self) -> list[dict[str, Any]]:
        if not self.output_path.exists():
            return []

        with self.output_path.open("r", encoding="utf-8") as file:
            return json.load(file)

    def save_records(self, records: list[dict[str, Any]]) -> None:
        with self.output_path.open("w", encoding="utf-8") as file:
            json.dump(records, file, indent=4)

    def get_max_price(self) -> float:
        records = self.load_records()
        if not records:
            return 0.0
        return max(record["price_usd"] for record in records)
