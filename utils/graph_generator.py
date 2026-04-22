from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt

from utils.file_handler import FileHandler


class GraphGenerator:
    """Generates a graph image from persisted BTC price records."""

    def __init__(
        self,
        input_file: str | Path = "btc_prices.json",
        output_file: str | Path = "btc_graph.png",
        file_handler: FileHandler | None = None,
    ) -> None:
        self.input_path = Path(input_file)
        self.output_path = Path(output_file)
        self.file_handler = file_handler or FileHandler(output_file=self.input_path)

    def generate_graph(self) -> str:
        """Create a line chart from the stored BTC records and return the image path."""

        if not self.input_path.exists():
            raise FileNotFoundError(f"{self.input_path} does not exist")

        records = self.file_handler.load_records()
        if not records:
            raise ValueError("No records found in JSON file")

        timestamps = [record.timestamp for record in records]
        prices = [record.price_usd for record in records]

        self.output_path.parent.mkdir(parents=True, exist_ok=True)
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
