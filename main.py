from __future__ import annotations

import argparse
import logging
import time
from datetime import datetime, timedelta
from typing import Callable, Sequence

from api.bitcoin_client import BTCClient
from bl.bitcoin_service import BTCService
from models.btc_price_record import BTCPriceRecord
from utils.email_sender import EmailSender
from utils.file_handler import FileHandler, build_output_filename
from utils.graph_generator import GraphGenerator
from utils.logger import configure_logging, get_logger


def build_argument_parser() -> argparse.ArgumentParser:
    """Create the CLI parser used by the main entry point."""

    parser = argparse.ArgumentParser(description="Bitcoin price collector")
    parser.add_argument("--duration", type=int, default=60, help="Duration in minutes")
    parser.add_argument("--interval", type=int, default=60, help="Interval in seconds")
    return parser


def run_collection(
    *,
    service: BTCService,
    duration_minutes: int,
    interval_seconds: int,
    logger: logging.Logger,
    sleep_func: Callable[[int], None] = time.sleep,
    now_provider: Callable[[], datetime] | None = None,
) -> list[BTCPriceRecord]:
    """Collect BTC records for the requested duration."""

    if duration_minutes <= 0:
        raise ValueError("duration_minutes must be greater than zero")
    if interval_seconds < 0:
        raise ValueError("interval_seconds must be zero or greater")

    current_time = now_provider or (lambda: datetime.now().astimezone())
    end_time = current_time() + timedelta(minutes=duration_minutes)
    collected_records: list[BTCPriceRecord] = []

    while current_time() < end_time:
        record = service.collect_single_record()
        service.save_record(record)
        collected_records.append(record)
        logger.info("Collected BTC record: %s", record.to_dict())
        if interval_seconds > 0 and current_time() < end_time:
            logger.info("Waiting %s seconds before the next collection cycle", interval_seconds)
            sleep_func(interval_seconds)

    return collected_records


def main(argv: Sequence[str] | None = None) -> int:
    """Run the Bitcoin collection workflow from the command line."""

    configure_logging()
    parser = build_argument_parser()
    args = parser.parse_args(argv)
    logger = get_logger("main")

    output_file = build_output_filename()
    file_handler = FileHandler(output_file=output_file)
    service = BTCService(
        client=BTCClient(),
        file_handler=file_handler,
        logger=get_logger("BTCService"),
    )

    logger.info("Starting BTC collection run")
    run_collection(
        service=service,
        duration_minutes=args.duration,
        interval_seconds=args.interval,
        logger=logger,
    )

    graph_generator = GraphGenerator(
        input_file=output_file,
        file_handler=file_handler,
    )
    graph_path = graph_generator.generate_graph()
    max_price = file_handler.get_max_price()

    email_sender = EmailSender()
    email_sender.send_email(
        subject="BTC Price Report",
        body=f"Maximum BTC price in the last run: {max_price} USD",
        attachment_path=graph_path,
    )

    logger.info("Graph saved to %s", graph_path)
    logger.info("Max price for run: %s", max_price)
    logger.info("JSON saved to %s", output_file)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
