from __future__ import annotations

import argparse
import logging
import time
from datetime import datetime, timedelta
from pathlib import Path
from typing import Callable, Sequence

from api.bitcoin_client import BTCClient
from bl.bitcoin_service import BTCService
from models.btc_price_record import BTCPriceRecord
from utils.email_sender import EmailSender
from utils.file_handler import FileHandler, build_output_filename
from utils.graph_generator import GraphGenerator
from utils.logger import configure_logging, get_logger
from utils.run_artifacts import create_run_output_dir
from utils.run_summary import write_run_summary


def _convert_time_value_to_seconds(*, value: float, unit: str, option_name: str) -> float:
    if value <= 0:
        raise ValueError(f"{option_name} must be greater than zero")

    multipliers = {
        "seconds": 1,
        "minutes": 60,
        "hours": 3600,
        "days": 86400,
    }
    if unit not in multipliers:
        raise ValueError(f"Unsupported {option_name} unit: {unit}")
    return value * multipliers[unit]


def build_argument_parser() -> argparse.ArgumentParser:
    """Create the CLI parser used by the main entry point."""

    parser = argparse.ArgumentParser(description="Bitcoin price collector")
    parser.add_argument("--duration", type=float, default=60, help="Collection duration value.")
    parser.add_argument(
        "--duration-unit",
        choices=("seconds", "minutes", "hours", "days"),
        default="minutes",
        help="Time unit for --duration.",
    )
    parser.add_argument("--interval", type=float, default=1, help="Collection interval value.")
    parser.add_argument(
        "--interval-unit",
        choices=("seconds", "minutes", "hours", "days"),
        default="seconds",
        help="Time unit for --interval.",
    )
    return parser


def run_collection(
    *,
    service: BTCService,
    duration_minutes: float | None = None,
    duration_seconds: float | None = None,
    interval_seconds: float = 60,
    logger: logging.Logger,
    sleep_func: Callable[[float], None] = time.sleep,
    now_provider: Callable[[], datetime] | None = None,
) -> list[BTCPriceRecord]:
    """Collect BTC records for the requested duration."""

    effective_duration_seconds = (
        duration_seconds
        if duration_seconds is not None
        else (duration_minutes * 60 if duration_minutes is not None else None)
    )
    if effective_duration_seconds is None:
        raise ValueError("Either duration_minutes or duration_seconds must be provided")
    if effective_duration_seconds <= 0:
        if duration_seconds is not None:
            raise ValueError("duration_seconds must be greater than zero")
        raise ValueError("duration_minutes must be greater than zero")
    if interval_seconds < 0:
        raise ValueError("interval_seconds must be zero or greater")

    current_time = now_provider or (lambda: datetime.now().astimezone())
    start_time = current_time()
    end_time = start_time + timedelta(seconds=effective_duration_seconds)
    step_seconds = interval_seconds if interval_seconds > 0 else effective_duration_seconds
    scheduled_time = start_time
    collected_records: list[BTCPriceRecord] = []
    logger.info(
        "Starting collection loop for %.2f seconds with interval %.2f seconds",
        effective_duration_seconds,
        interval_seconds,
    )

    while scheduled_time < end_time:
        record = service.collect_single_record(scheduled_at=scheduled_time)
        service.save_record(record)
        collected_records.append(record)
        logger.info("Collected BTC record: %s", record.to_dict())
        scheduled_time += timedelta(seconds=step_seconds)
        if interval_seconds > 0 and scheduled_time < end_time:
            logger.info("Waiting %s seconds before the next collection cycle", interval_seconds)
            sleep_func(interval_seconds)

    logger.info("Completed collection loop with %s record(s)", len(collected_records))
    return collected_records


def main(argv: Sequence[str] | None = None) -> int:
    """Run the Bitcoin collection workflow from the command line."""

    configure_logging()
    parser = build_argument_parser()
    args = parser.parse_args(argv)
    logger = get_logger("main")
    started_at = datetime.now().astimezone()
    run_dir = create_run_output_dir(timestamp=started_at)
    duration_seconds = _convert_time_value_to_seconds(
        value=args.duration,
        unit=args.duration_unit,
        option_name="duration",
    )
    interval_seconds = _convert_time_value_to_seconds(
        value=args.interval,
        unit=args.interval_unit,
        option_name="interval",
    ) if args.interval > 0 else 0.0

    output_file = run_dir / build_output_filename()
    graph_output_path = run_dir / "btc_graph.png"
    file_handler = FileHandler(output_file=output_file)
    service = BTCService(
        client=BTCClient(),
        file_handler=file_handler,
        logger=get_logger("BTCService"),
    )

    logger.info("Starting BTC collection run in %s", run_dir)
    records_collected = 0
    graph_path: str | None = None
    graph_metadata_path: str | None = None
    max_price: float | None = None

    try:
        records = run_collection(
            service=service,
            duration_seconds=duration_seconds,
            interval_seconds=interval_seconds,
            logger=logger,
        )
        records_collected = len(records)

        graph_generator = GraphGenerator(
            input_file=output_file,
            output_file=graph_output_path,
            file_handler=file_handler,
        )
        logger.info("Generating graph from %s", output_file)
        graph_path = graph_generator.generate_graph()
        graph_metadata_path = str(graph_generator.metadata_output_path)
        max_price = file_handler.get_max_price()

        logger.info("Sending email report with graph=%s and json=%s", graph_path, output_file)
        email_sender = EmailSender()
        email_sender.send_email(
            subject="BTC Price Report",
            body=(
                "The Bitcoin automation run completed successfully.\n"
                f"Maximum BTC price in the last run: {max_price} USD.\n"
            ),
            attachment_path=graph_path,
            summary_details={
                "Run started": started_at.strftime("%Y-%m-%d %H:%M:%S %Z"),
                "Records collected": str(records_collected),
                "Max BTC price": f"{max_price} USD",
                "JSON output": str(output_file),
                "Graph output": graph_path or "Not generated",
                "Graph metadata": graph_metadata_path or "Not generated",
            },
            assignment_items=[
                "Archive the Python code and automated tests into a ZIP file.",
                "Capture a screenshot of the received email in the inbox.",
                "Capture a screenshot of the graph output showing the timestamp and BPI.",
                f"Include the JSON output file generated by this run: {output_file}.",
            ],
            extra_attachment_paths=[output_file],
        )
    except Exception as exc:
        logger.info("Writing failed run summary for output %s", output_file)
        summary_path = write_run_summary(
            output_file=output_file,
            status="failed",
            started_at=started_at,
            finished_at=datetime.now().astimezone(),
            duration_seconds=duration_seconds,
            interval_seconds=interval_seconds,
            records_collected=records_collected,
            graph_path=graph_path,
            graph_metadata_path=graph_metadata_path,
            max_price=max_price,
            error=str(exc),
        )
        logger.error("Run summary saved to %s", summary_path)
        raise

    logger.info("Writing passed run summary for output %s", output_file)
    summary_path = write_run_summary(
        output_file=output_file,
        status="passed",
        started_at=started_at,
        finished_at=datetime.now().astimezone(),
        duration_seconds=duration_seconds,
        interval_seconds=interval_seconds,
        records_collected=records_collected,
        graph_path=graph_path,
        graph_metadata_path=graph_metadata_path,
        max_price=max_price,
    )

    logger.info("Graph saved to %s", graph_path)
    logger.info("Max price for run: %s", max_price)
    logger.info("JSON saved to %s", output_file)
    logger.info("Run summary saved to %s", summary_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
