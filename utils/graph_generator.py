from __future__ import annotations

import json
from collections import deque
from dataclasses import dataclass
from datetime import datetime, timedelta
from math import isnan
from pathlib import Path
from typing import Any

import matplotlib
from matplotlib.ticker import FuncFormatter
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from models.btc_price_record import BTCPriceRecord
from utils.file_handler import FileHandler
from utils.logger import get_logger


class GraphGenerator:
    """Generate a readable BTC price graph from validated record objects."""

    def __init__(
        self,
        input_file: str | Path = "btc_prices.json",
        output_file: str | Path = "btc_graph.png",
        file_handler: FileHandler | None = None,
        rolling_average_window: int | None = None,
    ) -> None:
        self.input_path = Path(input_file)
        self.output_path = Path(output_file)
        self.file_handler = file_handler or FileHandler(output_file=self.input_path)
        self.logger = get_logger(self.__class__.__name__)
        self.metadata_output_path = self.output_path.with_suffix(".meta.json")
        self.rolling_average_window = rolling_average_window

    @dataclass(frozen=True, slots=True)
    class BucketedPricePoint:
        scheduled_at: datetime
        average_price_usd: float
        sample_count: int
        latest_collected_at: datetime

    @dataclass(frozen=True, slots=True)
    class PlotSeries:
        positions: list[int]
        prices: list[float]
        forward_filled_slot_count: int

    def generate_graph(self) -> str:
        """Create a sorted, formatted line chart and return the image path."""

        self.logger.info("Starting graph generation from %s", self.input_path)

        if not self.input_path.exists() and self.file_handler.output_path == self.input_path:
            self.logger.error("Input file does not exist: %s", self.input_path)
            raise FileNotFoundError(f"{self.input_path} does not exist")

        records = self.file_handler.load_records()
        normalized_records = self._normalize_records(records)

        if not normalized_records:
            self.logger.error("No records found in JSON file: %s", self.input_path)
            raise ValueError("No records found in JSON file")

        bucketed_points = self._bucket_records_by_second(normalized_records)
        axis_timestamps = self._build_axis_timestamps(bucketed_points)
        plot_series = self._build_plot_series(bucketed_points, axis_timestamps)
        latest_point = bucketed_points[-1]
        min_point = min(bucketed_points, key=lambda point: point.average_price_usd)
        max_point = max(bucketed_points, key=lambda point: point.average_price_usd)
        smoothed_prices = self._build_smoothed_series(plot_series.prices)

        self.output_path.parent.mkdir(parents=True, exist_ok=True)

        price_range = max_point.average_price_usd - min_point.average_price_usd

        figure, axis = plt.subplots(figsize=(12, 6.8), constrained_layout=True)
        figure.suptitle("Bitcoin Price Index (USD)", fontsize=16, fontweight="bold")
        axis.plot(
            plot_series.positions,
            plot_series.prices,
            marker="o",
            markersize=5,
            linewidth=2,
            color="#1f77b4",
            label="1-second slots",
        )
        if smoothed_prices is not None:
            axis.plot(
                plot_series.positions,
                smoothed_prices,
                linewidth=2.2,
                color="#ff7f0e",
                alpha=0.9,
                label=f"Rolling average ({self.rolling_average_window}s)",
            )
        axis.set_title(
            (
                f"Samples: {len(normalized_records)} | "
                f"1s Buckets: {len(bucketed_points)} | "
                f"Normalized Slots: {len(axis_timestamps)} | "
                f"Range: {bucketed_points[0].scheduled_at.isoformat(timespec='seconds')} -> "
                f"{latest_point.scheduled_at.isoformat(timespec='seconds')}"
            ),
            fontsize=9,
            color="#444444",
            pad=14,
        )
        axis.set_xlabel("Scheduled Sample Time")
        axis.set_ylabel("BTC Price in USD")
        axis.grid(True, linestyle="--", linewidth=0.5, alpha=0.7)
        axis.yaxis.set_major_formatter(
            FuncFormatter(
                lambda value, _: f"${value:,.2f}" if price_range < 100 else f"${value:,.0f}"
            )
        )
        self._configure_price_axis(axis, plot_series.prices)
        self._configure_normalized_time_axis(axis, axis_timestamps)
        self._annotate_point(
            axis,
            self._position_for_timestamp(min_point.scheduled_at, axis_timestamps),
            min_point.average_price_usd,
            "Min",
            "#d62728",
        )
        self._annotate_point(
            axis,
            self._position_for_timestamp(max_point.scheduled_at, axis_timestamps),
            max_point.average_price_usd,
            "Max",
            "#2ca02c",
        )
        self._annotate_point(
            axis,
            self._position_for_timestamp(latest_point.scheduled_at, axis_timestamps),
            latest_point.average_price_usd,
            "Latest",
            "#1f77b4",
        )
        if smoothed_prices is not None:
            axis.legend(loc="best")

        self.logger.info("Saving BTC graph to %s", self.output_path)
        figure.savefig(self.output_path, dpi=150, bbox_inches="tight")
        plt.close(figure)
        self._write_graph_metadata(
            sample_count=len(normalized_records),
            bucket_count=len(bucketed_points),
            missing_bucket_count=len(axis_timestamps) - len(bucketed_points),
            normalized_slot_count=len(axis_timestamps),
            forward_filled_slot_count=plot_series.forward_filled_slot_count,
            first_normalized_slot=axis_timestamps[0],
            last_normalized_slot=axis_timestamps[-1],
            min_point=min_point,
            max_point=max_point,
            latest_point=latest_point,
        )
        self.logger.info(
            "Generated BTC graph with %s normalized slots at %s",
            len(axis_timestamps),
            self.output_path,
        )

        return str(self.output_path)

    def _write_graph_metadata(
        self,
        *,
        sample_count: int,
        bucket_count: int,
        missing_bucket_count: int,
        normalized_slot_count: int,
        forward_filled_slot_count: int,
        first_normalized_slot: datetime,
        last_normalized_slot: datetime,
        min_point: BucketedPricePoint,
        max_point: BucketedPricePoint,
        latest_point: BucketedPricePoint,
    ) -> None:
        metadata = {
            "output_file": str(self.output_path),
            "sample_count": sample_count,
            "bucket_count": bucket_count,
            "missing_bucket_count": missing_bucket_count,
            "normalized_slot_count": normalized_slot_count,
            "forward_filled_slot_count": forward_filled_slot_count,
            "normalized_slot_interval_seconds": 1,
            "first_normalized_slot": first_normalized_slot.isoformat(timespec="seconds"),
            "last_normalized_slot": last_normalized_slot.isoformat(timespec="seconds"),
            "rolling_average_window": self.rolling_average_window,
            "min_price_record": self._bucket_point_to_metadata(min_point),
            "max_price_record": self._bucket_point_to_metadata(max_point),
            "latest_price_record": self._bucket_point_to_metadata(latest_point),
        }
        self.logger.info("Saving graph metadata to %s", self.metadata_output_path)
        self.metadata_output_path.write_text(
            json.dumps(metadata, indent=4),
            encoding="utf-8",
        )
        self.logger.info("Wrote graph metadata to %s", self.metadata_output_path)

    @staticmethod
    def _annotate_point(axis: Any, x_position: int, price: float, label: str, color: str) -> None:
        axis.scatter([x_position], [price], color=color, s=35, zorder=3)
        axis.annotate(
            f"{label}: ${price:,.2f}",
            xy=(x_position, price),
            xytext=(10, 10),
            textcoords="offset points",
            fontsize=8,
            color=color,
            bbox={"boxstyle": "round,pad=0.2", "fc": "white", "ec": color, "alpha": 0.85},
        )

    def _bucket_records_by_second(self, records: list[BTCPriceRecord]) -> list[BucketedPricePoint]:
        bucket_map: dict[datetime, list[BTCPriceRecord]] = {}

        for record in sorted(records, key=lambda item: item.scheduled_at):
            bucket_time = record.scheduled_at.replace(microsecond=0)
            bucket_map.setdefault(bucket_time, []).append(record)

        bucketed_points: list[GraphGenerator.BucketedPricePoint] = []
        for bucket_time in sorted(bucket_map):
            bucket_records = bucket_map[bucket_time]
            average_price = sum(record.price_usd for record in bucket_records) / len(bucket_records)
            latest_collected_at = max(bucket_records, key=lambda record: record.collected_at).collected_at
            bucketed_points.append(
                self.BucketedPricePoint(
                    scheduled_at=bucket_time,
                    average_price_usd=average_price,
                    sample_count=len(bucket_records),
                    latest_collected_at=latest_collected_at,
                )
            )

        return bucketed_points

    def _build_axis_timestamps(self, bucketed_points: list[BucketedPricePoint]) -> list[datetime]:
        first_bucket = bucketed_points[0].scheduled_at
        last_bucket = bucketed_points[-1].scheduled_at
        timestamps: list[datetime] = []
        current_bucket = first_bucket
        while current_bucket <= last_bucket:
            timestamps.append(current_bucket)
            current_bucket += timedelta(seconds=1)
        return timestamps

    def _build_plot_series(
        self,
        bucketed_points: list[BucketedPricePoint],
        axis_timestamps: list[datetime],
    ) -> PlotSeries:
        buckets_by_timestamp = {
            point.scheduled_at: point
            for point in bucketed_points
        }
        positions = list(range(len(axis_timestamps)))
        prices: list[float] = []
        forward_filled_slot_count = 0
        last_price: float | None = None

        for timestamp in axis_timestamps:
            point = buckets_by_timestamp.get(timestamp)
            if point is not None:
                last_price = point.average_price_usd
            elif last_price is not None:
                # Missing scheduled samples keep the graph evenly spaced without inventing a new price.
                forward_filled_slot_count += 1
            else:
                raise ValueError("Cannot forward-fill a graph before the first known BTC price")
            assert last_price is not None
            prices.append(last_price)

        return self.PlotSeries(
            positions=positions,
            prices=prices,
            forward_filled_slot_count=forward_filled_slot_count,
        )

    def _build_smoothed_series(self, prices: list[float]) -> list[float] | None:
        if self.rolling_average_window is None:
            return None
        if self.rolling_average_window <= 1:
            return list(prices)

        smoothed_values: list[float] = []
        window: deque[float] = deque()
        window_sum = 0.0

        for price in prices:
            window.append(price)
            window_sum += price
            if len(window) > self.rolling_average_window:
                window_sum -= window.popleft()
            smoothed_values.append(window_sum / len(window))

        return smoothed_values

    @staticmethod
    def _bucket_point_to_metadata(point: BucketedPricePoint) -> dict[str, Any]:
        return {
            "scheduled_at": point.scheduled_at.isoformat(timespec="seconds"),
            "collected_at": point.latest_collected_at.isoformat(timespec="seconds"),
            "timestamp": point.scheduled_at.isoformat(timespec="seconds"),
            "price_usd": point.average_price_usd,
            "sample_count": point.sample_count,
        }

    def _configure_normalized_time_axis(self, axis: Any, axis_timestamps: list[datetime]) -> None:
        if not axis_timestamps:
            return

        total_slots = len(axis_timestamps)
        axis.set_xlim(-0.5, total_slots - 0.5)

        max_ticks = min(8, total_slots)
        if max_ticks <= 1:
            tick_positions = [0]
        else:
            step = max(1, (total_slots - 1) // (max_ticks - 1))
            tick_positions = list(range(0, total_slots, step))
            if tick_positions[-1] != total_slots - 1:
                tick_positions.append(total_slots - 1)

        tick_labels = [
            axis_timestamps[position].strftime("%Y-%m-%d\n%H:%M:%S")
            for position in tick_positions
        ]
        axis.set_xticks(tick_positions)
        axis.set_xticklabels(tick_labels, rotation=0, ha="center")

    @staticmethod
    def _configure_price_axis(axis: Any, prices: list[float]) -> None:
        if not prices:
            return

        min_price = min(prices)
        max_price = max(prices)
        price_range = max_price - min_price
        if price_range == 0:
            padding = max(abs(max_price) * 0.0005, 1.0)
        else:
            padding = max(price_range * 0.18, 1.0)

        axis.set_ylim(min_price - padding, max_price + padding)

    @staticmethod
    def _position_for_timestamp(timestamp: datetime, axis_timestamps: list[datetime]) -> int:
        return axis_timestamps.index(timestamp)

    def _normalize_records(self, records: list[Any]) -> list[BTCPriceRecord]:
        normalized_records: list[BTCPriceRecord] = []

        for record in records:
            normalized_records.append(self._normalize_record(record))

        return normalized_records

    def _normalize_record(self, record: Any) -> BTCPriceRecord:
        if isinstance(record, BTCPriceRecord):
            return record

        if isinstance(record, dict):
            raise ValueError("GraphGenerator expects BTCPriceRecord objects, not raw dictionaries")

        scheduled_at_value = getattr(record, "scheduled_at", None)
        timestamp_value = scheduled_at_value if scheduled_at_value is not None else getattr(record, "timestamp", None)
        collected_at_value = getattr(record, "collected_at", None)
        price_value = getattr(record, "price_usd", None)

        if timestamp_value is None:
            raise ValueError("Record is missing required field: timestamp")
        if price_value is None:
            raise ValueError("Record is missing required field: price_usd")

        if isinstance(timestamp_value, str):
            try:
                timestamp_value = datetime.fromisoformat(timestamp_value)
            except ValueError as exc:
                raise ValueError("Record contains an invalid ISO timestamp") from exc

        if isinstance(collected_at_value, str):
            try:
                collected_at_value = datetime.fromisoformat(collected_at_value)
            except ValueError as exc:
                raise ValueError("Record contains an invalid collected_at timestamp") from exc

        try:
            return BTCPriceRecord(
                scheduled_at=timestamp_value,
                collected_at=collected_at_value or timestamp_value,
                price_usd=price_value,
            )
        except Exception as exc:
            raise ValueError(f"Invalid record for graph generation: {exc}") from exc
