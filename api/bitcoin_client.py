from __future__ import annotations

from dataclasses import dataclass
import logging
import random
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


@dataclass(frozen=True, slots=True)
class APIRequestTrace:
    """Diagnostic metadata about the most recent API request attempt."""

    url: str
    attempt: int
    max_retries: int
    elapsed_seconds: float
    status_code: int | None
    retryable: bool
    error: str | None = None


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
        sleep_func: Callable[[float], None] = time.sleep,
        jitter_func: Callable[[], float] | None = None,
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
        self.jitter_func = jitter_func or (lambda: random.uniform(0, 0.25))
        self.logger = logger or get_logger(self.__class__.__name__)
        self.last_request_trace: APIRequestTrace | None = None

    def get_spot_price_payload(self) -> dict[str, Any]:
        """Fetch the raw JSON payload from Coinbase."""

        last_error: BTCClientError | None = None

        for attempt in range(1, self.max_retries + 1):
            self.logger.info(
                "Requesting BTC spot price payload from %s (attempt %s/%s, timeout=%ss)",
                self.base_url,
                attempt,
                self.max_retries,
                self.timeout_seconds,
            )

            request_started_at = time.perf_counter()
            status_code: int | None = None

            try:
                response = self.session.get(self.base_url, timeout=self.timeout_seconds)
                status_code = getattr(response, "status_code", None)
                response.raise_for_status()
                payload = response.json()
            except requests.RequestException as exc:
                retryable = self._is_retryable_http_error(exc)
                elapsed_seconds = time.perf_counter() - request_started_at
                last_error = BTCClientError(f"Failed to call BTC API: {exc}")
                self.last_request_trace = APIRequestTrace(
                    url=self.base_url,
                    attempt=attempt,
                    max_retries=self.max_retries,
                    elapsed_seconds=elapsed_seconds,
                    status_code=self._extract_status_code(exc, status_code),
                    retryable=retryable,
                    error=str(last_error),
                )
            except ValueError as exc:
                elapsed_seconds = time.perf_counter() - request_started_at
                last_error = BTCClientError("BTC API returned invalid JSON")
                self.last_request_trace = APIRequestTrace(
                    url=self.base_url,
                    attempt=attempt,
                    max_retries=self.max_retries,
                    elapsed_seconds=elapsed_seconds,
                    status_code=status_code,
                    retryable=False,
                    error=str(last_error),
                )
            else:
                elapsed_seconds = time.perf_counter() - request_started_at
                if not isinstance(payload, dict):
                    last_error = BTCClientError("BTC API returned an unexpected payload type")
                    self.last_request_trace = APIRequestTrace(
                        url=self.base_url,
                        attempt=attempt,
                        max_retries=self.max_retries,
                        elapsed_seconds=elapsed_seconds,
                        status_code=status_code,
                        retryable=False,
                        error=str(last_error),
                    )
                else:
                    self.last_request_trace = APIRequestTrace(
                        url=self.base_url,
                        attempt=attempt,
                        max_retries=self.max_retries,
                        elapsed_seconds=elapsed_seconds,
                        status_code=status_code,
                        retryable=False,
                    )
                    self.logger.info(
                        "Received BTC API response successfully with status %s in %.3f seconds",
                        status_code,
                        elapsed_seconds,
                    )
                    return payload

            assert self.last_request_trace is not None
            self.logger.error(
                "BTC API attempt %s failed after %.3f seconds with status %s: %s",
                attempt,
                self.last_request_trace.elapsed_seconds,
                self.last_request_trace.status_code,
                last_error,
            )

            if attempt < self.max_retries and self.last_request_trace.retryable:
                delay_seconds = self._compute_retry_delay(attempt)
                self.logger.warning(
                    "Retrying BTC API request in %.2f seconds",
                    delay_seconds,
                )
                if delay_seconds > 0:
                    self.sleep_func(delay_seconds)
            elif attempt < self.max_retries and not self.last_request_trace.retryable:
                self.logger.error("Encountered a non-retryable BTC API error, aborting retries")
                break

        assert last_error is not None
        raise last_error

    def _compute_retry_delay(self, attempt: int) -> float:
        if self.retry_delay_seconds <= 0:
            return 0.0
        base_delay = self.retry_delay_seconds * (2 ** (attempt - 1))
        return round(base_delay + self.jitter_func(), 2)

    @staticmethod
    def _extract_status_code(exc: requests.RequestException, fallback: int | None) -> int | None:
        response = getattr(exc, "response", None)
        status_code = getattr(response, "status_code", None)
        return status_code if isinstance(status_code, int) else fallback

    def _is_retryable_http_error(self, exc: requests.RequestException) -> bool:
        if isinstance(exc, (requests.Timeout, requests.ConnectionError)):
            return True

        status_code = self._extract_status_code(exc, None)
        if status_code is None:
            return True

        if status_code == 429 or 500 <= status_code < 600:
            return True
        return False
