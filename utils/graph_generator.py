from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import Any

import matplotlib
import matplotlib.dates as mdates
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from models.btc_price_record import BTCPriceRecord
from utils.file_handler import FileHandler
from utils.logger import get_logger


class GraphGenerator:
    """Generate a readable BTC price graph from validated record objects."""

    def __init__(
        self,
        input_file: str | Path = "btc_prices.json",
        output_file: str | Path = "btc_graph.png",
        file_handler: FileHandler | None = None,
    ) -> None:
        self.input_path = Path(input_file)
        self.output_path = Path(output_file)
        self.file_handler = file_handler or FileHandler(output_file=self.input_path)
        self.logger = get_logger(self.__class__.__name__)

    def generate_graph(self) -> str:
        """Create a sorted, formatted line chart and return the image path."""

        self.logger.info("Starting graph generation from %s", self.input_path)

        if not self.input_path.exists() and self.file_handler.output_path == self.input_path:
            self.logger.error("Input file does not exist: %s", self.input_path)
            raise FileNotFoundError(f"{self.input_path} does not exist")

        records = self.file_handler.load_records()
        normalized_records = self._normalize_records(records)

        if not normalized_records:
            self.logger.error("No records found in JSON file: %s", self.input_path)
            raise ValueError("No records found in JSON file")

        sorted_records = sorted(normalized_records, key=lambda record: record.timestamp)
        timestamps = [record.timestamp for record in sorted_records]
        prices = [record.price_usd for record in sorted_records]

        self.output_path.parent.mkdir(parents=True, exist_ok=True)

        figure, axis = plt.subplots(figsize=(12, 6), constrained_layout=True)
        axis.plot(
            timestamps,
            prices,
            marker="o",
            markersize=5,
            linewidth=2,
            color="#1f77b4",
        )
        axis.set_title("Bitcoin Price Index (USD)")
        axis.set_xlabel("Timestamp")
        axis.set_ylabel("BTC Price in USD")
        axis.grid(True, linestyle="--", linewidth=0.5, alpha=0.7)
        axis.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m-%d\n%H:%M"))
        axis.xaxis.set_major_locator(mdates.AutoDateLocator(minticks=3, maxticks=8))
        figure.autofmt_xdate(rotation=0, ha="center")

        figure.savefig(self.output_path, dpi=150, bbox_inches="tight")
        plt.close(figure)
        self.logger.info(
            "Generated BTC graph with %s points at %s",
            len(sorted_records),
            self.output_path,
        )

        return str(self.output_path)

    def _normalize_records(self, records: list[Any]) -> list[BTCPriceRecord]:
        normalized_records: list[BTCPriceRecord] = []

        for record in records:
            normalized_records.append(self._normalize_record(record))

        return normalized_records

    def _normalize_record(self, record: Any) -> BTCPriceRecord:
        if isinstance(record, BTCPriceRecord):
            return record

        if isinstance(record, dict):
            raise ValueError("GraphGenerator expects BTCPriceRecord objects, not raw dictionaries")

        timestamp_value = getattr(record, "timestamp", None)
        price_value = getattr(record, "price_usd", None)

        if timestamp_value is None:
            raise ValueError("Record is missing required field: timestamp")
        if price_value is None:
            raise ValueError("Record is missing required field: price_usd")

        if isinstance(timestamp_value, str):
            try:
                timestamp_value = datetime.fromisoformat(timestamp_value)
            except ValueError as exc:
                raise ValueError("Record contains an invalid ISO timestamp") from exc

        try:
            return BTCPriceRecord(timestamp=timestamp_value, price_usd=price_value)
        except Exception as exc:
            raise ValueError(f"Invalid record for graph generation: {exc}") from exc
