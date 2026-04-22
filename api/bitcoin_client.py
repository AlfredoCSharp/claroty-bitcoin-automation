from __future__ import annotations

import logging
from typing import Any, Protocol

import requests

from utils.logger import get_logger


class HTTPSession(Protocol):
    """Small protocol to make HTTP interactions mock-friendly."""

    def get(self, url: str, timeout: int) -> requests.Response:
        ...


class BTCClientError(RuntimeError):
    """Raised when the Bitcoin price API call fails or returns invalid JSON."""


class BTCClient:
    """HTTP client responsible only for fetching raw JSON from the BTC API."""

    BASE_URL = "https://api.coinbase.com/v2/prices/BTC-USD/spot"

    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout_seconds: int = 10,
        session: HTTPSession | None = None,
        logger: logging.Logger | None = None,
    ) -> None:
        if timeout_seconds <= 0:
            raise ValueError("timeout_seconds must be greater than zero")

        self.base_url = base_url or self.BASE_URL
        self.timeout_seconds = timeout_seconds
        self.session = session or requests
        self.logger = logger or get_logger(self.__class__.__name__)

    def get_spot_price_payload(self) -> dict[str, Any]:
        """Fetch the raw JSON payload from Coinbase."""

        self.logger.info("Requesting BTC spot price payload from %s", self.base_url)

        try:
            response = self.session.get(self.base_url, timeout=self.timeout_seconds)
            response.raise_for_status()
        except requests.RequestException as exc:
            raise BTCClientError(f"Failed to call BTC API: {exc}") from exc

        try:
            payload = response.json()
        except ValueError as exc:
            raise BTCClientError("BTC API returned invalid JSON") from exc

        if not isinstance(payload, dict):
            raise BTCClientError("BTC API returned an unexpected payload type")

        self.logger.info("Received BTC API response successfully")
        return payload
