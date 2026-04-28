from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Iterable

from models.btc_price_record import BTCPriceRecord, BTCPriceRecordValidationError
from utils.logger import get_logger


class FileHandlerError(RuntimeError):
    """Raised when BTC data cannot be loaded from or saved to disk."""


def build_output_filename(timestamp: datetime | None = None) -> str:
    """Create a per-run JSON filename based on local date and time."""

    current_time = timestamp or datetime.now().astimezone()
    return f"btc_prices_{current_time.strftime('%Y-%m-%d_%H-%M-%S')}.json"


class FileHandler:
    """Persists and restores BTC price records from JSON files."""

    def __init__(self, output_file: str | Path = "btc_prices.json") -> None:
        if not str(output_file).strip():
            raise ValueError("output_file must not be empty")

        self.output_path = Path(output_file)
        self.logger = get_logger(self.__class__.__name__)

    def load_records(self) -> list[BTCPriceRecord]:
        """Load all BTC records from disk, returning an empty list when no file exists."""

        if not self.output_path.exists():
            self.logger.info("Output file does not exist yet: %s", self.output_path)
            return []

        try:
            with self.output_path.open("r", encoding="utf-8") as file:
                raw_data = json.load(file)
        except json.JSONDecodeError as exc:
            self.logger.error("Output file contains invalid JSON: %s", self.output_path)
            raise FileHandlerError(f"Output file contains invalid JSON: {self.output_path}") from exc
        except OSError as exc:
            self.logger.error("Unable to read output file: %s", self.output_path)
            raise FileHandlerError(f"Unable to read output file: {self.output_path}") from exc

        if not isinstance(raw_data, list):
            self.logger.error("Output JSON must contain a list of BTC records: %s", self.output_path)
            raise FileHandlerError("Output JSON must contain a list of BTC records")

        try:
            records = [BTCPriceRecord.from_dict(item) for item in raw_data]
        except BTCPriceRecordValidationError as exc:
            self.logger.error("Output JSON contains invalid BTC record data: %s", exc)
            raise FileHandlerError(f"Output JSON contains invalid BTC record data: {exc}") from exc

        self.logger.info("Loaded %s BTC records from %s", len(records), self.output_path)
        return records

    def save_records(self, records: Iterable[BTCPriceRecord]) -> None:
        """Persist the full record collection to disk."""

        serialized_records = [self._coerce_record(record).to_dict() for record in records]

        try:
            self.output_path.parent.mkdir(parents=True, exist_ok=True)
            with self.output_path.open("w", encoding="utf-8") as file:
                json.dump(serialized_records, file, indent=4)
        except OSError as exc:
            self.logger.error("Unable to write output file: %s", self.output_path)
            raise FileHandlerError(f"Unable to write output file: {self.output_path}") from exc

        self.logger.info("Saved %s BTC records to %s", len(serialized_records), self.output_path)

    def append_record(self, record: BTCPriceRecord) -> None:
        """Append a single validated record to the existing persisted collection."""

        normalized_record = self._coerce_record(record)
        records = self.load_records()
        records.append(normalized_record)
        self.save_records(records)

    def get_max_price(self) -> float:
        """Return the highest BTC price stored in the output file."""

        max_record = self.get_max_record()
        if max_record is None:
            self.logger.info("No BTC records available when calculating max price")
            return 0.0
        return max_record.price_usd

    def get_max_record(self) -> BTCPriceRecord | None:
        """Return the highest-priced persisted record or None when the dataset is empty."""

        records = self.load_records()
        if not records:
            self.logger.info("No BTC records available when calculating max record")
            return None
        max_record = max(records, key=lambda record: record.price_usd)
        self.logger.info("Calculated max BTC price %.2f from %s records", max_record.price_usd, len(records))
        return max_record

    @staticmethod
    def _coerce_record(record: BTCPriceRecord) -> BTCPriceRecord:
        if isinstance(record, BTCPriceRecord):
            return record
        raise TypeError("records must contain BTCPriceRecord instances")
