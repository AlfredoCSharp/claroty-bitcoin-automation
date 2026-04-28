from __future__ import annotations

import logging
from datetime import datetime
from typing import Callable

from api.bitcoin_client import BTCClient, BTCClientError
from models.btc_price_record import BTCPriceRecord, BTCPriceRecordValidationError
from utils.file_handler import FileHandler
from utils.logger import get_logger


class BTCServiceError(RuntimeError):
    """Raised when BTC business logic cannot produce or persist a valid record."""


class BTCService:
    """Coordinates API payloads, domain validation, and persistence."""

    def __init__(
        self,
        *,
        client: BTCClient | None = None,
        file_handler: FileHandler | None = None,
        now_provider: Callable[[], datetime] | None = None,
        logger: logging.Logger | None = None,
    ) -> None:
        self.client = client or BTCClient()
        self.file_handler = file_handler or FileHandler()
        self.now_provider = now_provider or (lambda: datetime.now().astimezone())
        self.logger = logger or get_logger(self.__class__.__name__)

    def fetch_current_price(self) -> float:
        """Return the current BTC price as a float for callers that need just the amount."""

        return self.collect_single_record().price_usd

    def collect_single_record(
        self,
        *,
        scheduled_at: datetime | None = None,
        collected_at: datetime | None = None,
    ) -> BTCPriceRecord:
        """Fetch, validate, and build a single BTC domain record."""

        self.logger.info("Collecting a single BTC price record")

        try:
            payload = self.client.get_spot_price_payload()
            effective_scheduled_at = scheduled_at or self.now_provider()
            effective_collected_at = collected_at or self.now_provider()
            record = BTCPriceRecord.from_api_payload(
                payload,
                timestamp=effective_scheduled_at,
                collected_at=effective_collected_at,
            )
        except (BTCClientError, BTCPriceRecordValidationError) as exc:
            raise BTCServiceError(f"Failed to collect BTC record: {exc}") from exc

        self.logger.info("Created BTC record: %s", record.to_dict())
        return record

    def save_record(self, record: BTCPriceRecord) -> None:
        """Append a validated record to the configured JSON output."""

        if not isinstance(record, BTCPriceRecord):
            raise TypeError("record must be a BTCPriceRecord instance")

        try:
            self.logger.info("Saving BTC record to %s", self.file_handler.output_path)
            append_record = getattr(self.file_handler, "append_record", None)
            has_explicit_instance_append = "append_record" in vars(self.file_handler)
            has_class_append = callable(getattr(type(self.file_handler), "append_record", None))
            if callable(append_record) and (has_explicit_instance_append or has_class_append):
                self.file_handler.append_record(record)
            else:
                records = self.file_handler.load_records()
                records.append(record)
                self.file_handler.save_records(records)
        except Exception as exc:
            raise BTCServiceError(f"Failed to save BTC record: {exc}") from exc

        self.logger.info("Persisted BTC record to %s", self.file_handler.output_path)
