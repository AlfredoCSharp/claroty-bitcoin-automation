from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from math import isfinite
from typing import Any, Mapping


class BTCPriceRecordValidationError(ValueError):
    """Raised when BTC price data cannot be represented as a valid domain record."""


@dataclass(frozen=True, slots=True)
class BTCPriceRecord:
    """Validated domain model for a single Bitcoin price sample."""

    timestamp: datetime
    price_usd: float

    def __post_init__(self) -> None:
        if not isinstance(self.timestamp, datetime):
            raise BTCPriceRecordValidationError("timestamp must be a datetime instance")
        if self.timestamp.tzinfo is None or self.timestamp.utcoffset() is None:
            raise BTCPriceRecordValidationError("timestamp must include timezone information")
        if not isinstance(self.price_usd, (int, float)):
            raise BTCPriceRecordValidationError("price_usd must be numeric")

        normalized_price = float(self.price_usd)
        if not isfinite(normalized_price) or normalized_price <= 0:
            raise BTCPriceRecordValidationError("price_usd must be a positive finite number")

        object.__setattr__(self, "price_usd", normalized_price)

    @classmethod
    def from_api_payload(
        cls,
        payload: Mapping[str, Any],
        timestamp: datetime,
    ) -> "BTCPriceRecord":
        """Build a record from the raw Coinbase API response payload."""

        if not isinstance(payload, Mapping):
            raise BTCPriceRecordValidationError("API payload must be a mapping")

        data = payload.get("data")
        if not isinstance(data, Mapping):
            raise BTCPriceRecordValidationError("API payload is missing a valid 'data' object")

        amount = data.get("amount")
        if amount in (None, ""):
            raise BTCPriceRecordValidationError("API payload is missing the BTC price amount")

        try:
            price_usd = float(amount)
        except (TypeError, ValueError) as exc:
            raise BTCPriceRecordValidationError("API payload contains an invalid BTC price amount") from exc

        return cls(timestamp=timestamp, price_usd=price_usd)

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> "BTCPriceRecord":
        """Deserialize a record stored in the JSON output file."""

        if not isinstance(data, Mapping):
            raise BTCPriceRecordValidationError("Stored record must be a mapping")

        timestamp_value = data.get("timestamp")
        price_value = data.get("price_usd")
        if not isinstance(timestamp_value, str):
            raise BTCPriceRecordValidationError("Stored record is missing a valid timestamp string")

        try:
            timestamp = datetime.fromisoformat(timestamp_value)
        except ValueError as exc:
            raise BTCPriceRecordValidationError("Stored record contains an invalid timestamp") from exc

        return cls(timestamp=timestamp, price_usd=price_value)

    def to_dict(self) -> dict[str, Any]:
        """Serialize the record to the persisted JSON shape."""

        return {
            "timestamp": self.timestamp.isoformat(timespec="seconds"),
            "price_usd": self.price_usd,
        }
