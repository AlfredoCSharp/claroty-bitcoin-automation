from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from math import isfinite
from typing import Any, Mapping


class BTCPriceRecordValidationError(ValueError):
    """Raised when BTC price data cannot be represented as a valid domain record."""


@dataclass(frozen=True, slots=True, init=False)
class BTCPriceRecord:
    """Validated domain model for a single Bitcoin price sample."""

    scheduled_at: datetime
    collected_at: datetime
    price_usd: float

    def __init__(
        self,
        *,
        timestamp: datetime | None = None,
        scheduled_at: datetime | None = None,
        collected_at: datetime | None = None,
        price_usd: float,
    ) -> None:
        effective_scheduled_at = scheduled_at or timestamp
        effective_collected_at = collected_at or effective_scheduled_at

        if not isinstance(effective_scheduled_at, datetime):
            raise BTCPriceRecordValidationError("scheduled_at must be a datetime instance")
        if effective_scheduled_at.tzinfo is None or effective_scheduled_at.utcoffset() is None:
            raise BTCPriceRecordValidationError("scheduled_at must include timezone information")
        if not isinstance(effective_collected_at, datetime):
            raise BTCPriceRecordValidationError("collected_at must be a datetime instance")
        if effective_collected_at.tzinfo is None or effective_collected_at.utcoffset() is None:
            raise BTCPriceRecordValidationError("collected_at must include timezone information")
        if not isinstance(price_usd, (int, float)):
            raise BTCPriceRecordValidationError("price_usd must be numeric")

        normalized_price = float(price_usd)
        if not isfinite(normalized_price) or normalized_price <= 0:
            raise BTCPriceRecordValidationError("price_usd must be a positive finite number")

        object.__setattr__(self, "scheduled_at", effective_scheduled_at)
        object.__setattr__(self, "collected_at", effective_collected_at)
        object.__setattr__(self, "price_usd", normalized_price)

    @property
    def timestamp(self) -> datetime:
        """Backward-compatible alias for the scheduled sample time."""

        return self.scheduled_at

    @classmethod
    def from_api_payload(
        cls,
        payload: Mapping[str, Any],
        timestamp: datetime,
        *,
        collected_at: datetime | None = None,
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

        return cls(
            scheduled_at=timestamp,
            collected_at=collected_at or timestamp,
            price_usd=price_usd,
        )

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> "BTCPriceRecord":
        """Deserialize a record stored in the JSON output file."""

        if not isinstance(data, Mapping):
            raise BTCPriceRecordValidationError("Stored record must be a mapping")

        timestamp_value = data.get("scheduled_at") or data.get("timestamp")
        collected_at_value = data.get("collected_at") or timestamp_value
        price_value = data.get("price_usd")
        if not isinstance(timestamp_value, str):
            raise BTCPriceRecordValidationError("Stored record is missing a valid timestamp string")
        if not isinstance(collected_at_value, str):
            raise BTCPriceRecordValidationError("Stored record is missing a valid collected_at string")

        try:
            timestamp = datetime.fromisoformat(timestamp_value)
        except ValueError as exc:
            raise BTCPriceRecordValidationError("Stored record contains an invalid timestamp") from exc
        try:
            collected_at = datetime.fromisoformat(collected_at_value)
        except ValueError as exc:
            raise BTCPriceRecordValidationError("Stored record contains an invalid collected_at") from exc

        return cls(scheduled_at=timestamp, collected_at=collected_at, price_usd=price_value)

    def to_dict(self) -> dict[str, Any]:
        """Serialize the record to the persisted JSON shape."""

        return {
            "timestamp": self.scheduled_at.isoformat(timespec="seconds"),
            "scheduled_at": self.scheduled_at.isoformat(timespec="seconds"),
            "collected_at": self.collected_at.isoformat(timespec="seconds"),
            "price_usd": self.price_usd,
        }
