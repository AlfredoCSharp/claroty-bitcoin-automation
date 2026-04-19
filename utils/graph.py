import json
from datetime import datetime
from pathlib import Path

import matplotlib.pyplot as plt


class GraphGenerator:
    def __init__(self, input_file: str = "btc_prices.json", output_file: str = "btc_graph.png") -> None:
        self.input_path = Path(input_file)
        self.output_path = Path(output_file)

    def generate_graph(self) -> str:
        if not self.input_path.exists():
            raise FileNotFoundError(f"{self.input_path} does not exist")

        with self.input_path.open("r", encoding="utf-8") as file:
            records = json.load(file)

        if not records:
            raise ValueError("No records found in JSON file")

        timestamps = [
            datetime.strptime(record["timestamp"], "%Y-%m-%d %H:%M:%S")
            for record in records
        ]
        prices = [record["price_usd"] for record in records]

        plt.figure(figsize=(12, 6))
        plt.plot(timestamps, prices, marker="o")
        plt.title("Bitcoin Price Index (USD)")
        plt.xlabel("Timestamp")
        plt.ylabel("BTC Price in USD")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.grid(True)

        plt.savefig(self.output_path)
        plt.close()

        return str(self.output_path)