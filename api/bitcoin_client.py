from __future__ import annotations

import logging
import time
from typing import Any, Callable, Protocol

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
        max_retries: int = 3,
        retry_delay_seconds: int = 2,
        session: HTTPSession | None = None,
        sleep_func: Callable[[int], None] = time.sleep,
        logger: logging.Logger | None = None,
    ) -> None:
        if timeout_seconds <= 0:
            raise ValueError("timeout_seconds must be greater than zero")
        if max_retries <= 0:
            raise ValueError("max_retries must be greater than zero")
        if retry_delay_seconds < 0:
            raise ValueError("retry_delay_seconds must be zero or greater")

        self.base_url = base_url or self.BASE_URL
        self.timeout_seconds = timeout_seconds
        self.max_retries = max_retries
        self.retry_delay_seconds = retry_delay_seconds
        self.session = session or requests
        self.sleep_func = sleep_func
        self.logger = logger or get_logger(self.__class__.__name__)

    def get_spot_price_payload(self) -> dict[str, Any]:
        """Fetch the raw JSON payload from Coinbase."""

        last_error: BTCClientError | None = None

        for attempt in range(1, self.max_retries + 1):
            self.logger.info(
                "Requesting BTC spot price payload from %s (attempt %s/%s)",
                self.base_url,
                attempt,
                self.max_retries,
            )

            try:
                response = self.session.get(self.base_url, timeout=self.timeout_seconds)
                response.raise_for_status()
                payload = response.json()
            except requests.RequestException as exc:
                last_error = BTCClientError(f"Failed to call BTC API: {exc}")
            except ValueError as exc:
                last_error = BTCClientError("BTC API returned invalid JSON")
            else:
                if not isinstance(payload, dict):
                    last_error = BTCClientError("BTC API returned an unexpected payload type")
                else:
                    self.logger.info("Received BTC API response successfully")
                    return payload

            self.logger.error("BTC API attempt %s failed: %s", attempt, last_error)

            if attempt < self.max_retries:
                self.logger.warning(
                    "Retrying BTC API request in %s seconds",
                    self.retry_delay_seconds,
                )
                if self.retry_delay_seconds > 0:
                    self.sleep_func(self.retry_delay_seconds)

        assert last_error is not None
        raise last_error
