from __future__ import annotations

import logging
import os
from pathlib import Path


APP_LOGGER_NAME = "btc_app"
DEFAULT_FORMAT = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
CONSOLE_HANDLER_NAME = "btc_app_console"
FILE_HANDLER_NAME = "btc_app_file"


def _parse_log_level(value: str, *, default: int) -> int:
    level_name = (value or "").strip().upper()
    if not level_name:
        return default

    level = getattr(logging, level_name, None)
    if not isinstance(level, int):
        raise ValueError(f"Unsupported log level: {value}")
    return level


def configure_logging(
    *,
    console_level: str | int | None = None,
    file_level: str | int | None = None,
    log_file: str | Path = "logs/app.log",
) -> logging.Logger:
    """Configure the shared application logger once for CLI/runtime usage."""

    logger = logging.getLogger(APP_LOGGER_NAME)
    logger.setLevel(logging.DEBUG)
    logger.propagate = False

    logs_dir = Path(log_file).parent
    logs_dir.mkdir(parents=True, exist_ok=True)

    resolved_console_level = (
        console_level
        if isinstance(console_level, int)
        else _parse_log_level(
            str(console_level or os.getenv("APP_CONSOLE_LOG_LEVEL", "INFO")),
            default=logging.INFO,
        )
    )
    resolved_file_level = (
        file_level
        if isinstance(file_level, int)
        else _parse_log_level(
            str(file_level or os.getenv("APP_FILE_LOG_LEVEL", "DEBUG")),
            default=logging.DEBUG,
        )
    )

    formatter = logging.Formatter(DEFAULT_FORMAT)

    existing_handlers = {getattr(handler, "name", ""): handler for handler in logger.handlers}

    console_handler = existing_handlers.get(CONSOLE_HANDLER_NAME)
    if console_handler is None:
        console_handler = logging.StreamHandler()
        console_handler.name = CONSOLE_HANDLER_NAME
        logger.addHandler(console_handler)
    console_handler.setLevel(resolved_console_level)
    console_handler.setFormatter(formatter)

    file_handler = existing_handlers.get(FILE_HANDLER_NAME)
    if file_handler is None:
        file_handler = logging.FileHandler(log_file, encoding="utf-8")
        file_handler.name = FILE_HANDLER_NAME
        logger.addHandler(file_handler)
    file_handler.setLevel(resolved_file_level)
    file_handler.setFormatter(formatter)

    return logger


def get_logger(name: str) -> logging.Logger:
    """Return a child logger that participates in the shared logging tree."""

    qualified_name = name if name.startswith(f"{APP_LOGGER_NAME}.") else f"{APP_LOGGER_NAME}.{name}"
    return logging.getLogger(qualified_name)
