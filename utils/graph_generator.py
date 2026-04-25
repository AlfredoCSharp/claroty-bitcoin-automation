from __future__ import annotations

import json
from collections import deque
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

from models.btc_price_record import BTCPriceRecord
from utils.file_handler import FileHandler
from utils.logger import get_logger


class GraphGenerator:
    """Generate a readable BTC price graph from validated BTC price records.

    Important design:
    - Records are sorted by scheduled_at.
    - X-axis uses equal visual positions: 0, 1, 2, 3...
    - Real timestamps are used only as labels and metadata.
    - This prevents irregular API arrival times from making dots appear too close/far.
    """

    def __init__(
        self,
        input_file: str | Path = "btc_prices.json",
        output_file: str | Path = "btc_graph.png",
        file_handler: FileHandler | None = None,
        rolling_average_window: int | None = None,
        use_step_chart: bool = True,
    ) -> None:
        self.input_path = Path(input_file)
        self.output_path = Path(output_file)
        self.file_handler = file_handler or FileHandler(output_file=self.input_path)
        self.logger = get_logger(self.__class__.__name__)
        self.metadata_output_path = self.output_path.with_suffix(".meta.json")
        self.rolling_average_window = rolling_average_window
        self.use_step_chart = use_step_chart

    @dataclass(frozen=True, slots=True)
    class GraphPoint:
        scheduled_at: datetime
        collected_at: datetime
        price_usd: float

    def generate_graph(self) -> str:
        self.logger.info("Starting graph generation from %s", self.input_path)

        if not self.input_path.exists() and self.file_handler.output_path == self.input_path:
            self.logger.error("Input file does not exist: %s", self.input_path)
            raise FileNotFoundError(f"{self.input_path} does not exist")

        records = self.file_handler.load_records()
        normalized_records = self._normalize_records(records)

        if not normalized_records:
            self.logger.error("No records found in JSON file: %s", self.input_path)
            raise ValueError("No records found in JSON file")

        graph_points = self._build_graph_points(normalized_records)

        x_positions = list(range(len(graph_points)))
        y_prices = [point.price_usd for point in graph_points]
        smoothed_prices = self._build_smoothed_series(y_prices)

        min_point = min(graph_points, key=lambda point: point.price_usd)
        max_point = max(graph_points, key=lambda point: point.price_usd)
        latest_point = graph_points[-1]
        price_range = max_point.price_usd - min_point.price_usd

        self.output_path.parent.mkdir(parents=True, exist_ok=True)

        figure, axis = plt.subplots(figsize=(12, 6.8), constrained_layout=True)
        figure.suptitle("Bitcoin Price Index (USD)", fontsize=16, fontweight="bold")

        drawstyle = "steps-post" if self.use_step_chart else "default"

        axis.plot(
            x_positions,
            y_prices,
            marker="o",
            markersize=5,
            linewidth=2,
            drawstyle=drawstyle,
            label="BTC price samples",
        )

        if smoothed_prices is not None:
            axis.plot(
                x_positions,
                smoothed_prices,
                linewidth=2.2,
                alpha=0.9,
                label=f"Rolling average ({self.rolling_average_window} samples)",
            )

        axis.set_title(
            (
                f"Samples: {len(graph_points)} | "
                f"Range: {graph_points[0].scheduled_at.isoformat(timespec='seconds')} -> "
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

        self._configure_price_axis(axis, y_prices)
        self._configure_time_axis(axis, graph_points)

        self._annotate_point(
            axis,
            graph_points.index(min_point),
            min_point.price_usd,
            "Min",
            "#d62728",
        )
        self._annotate_point(
            axis,
            graph_points.index(max_point),
            max_point.price_usd,
            "Max",
            "#2ca02c",
        )
        self._annotate_point(
            axis,
            graph_points.index(latest_point),
            latest_point.price_usd,
            "Latest",
            "#1f77b4",
        )

        if smoothed_prices is not None:
            axis.legend(loc="best")

        self.logger.info("Saving BTC graph to %s", self.output_path)
        figure.savefig(self.output_path, dpi=150, bbox_inches="tight")
        plt.close(figure)

        self._write_graph_metadata(
            sample_count=len(graph_points),
            min_point=min_point,
            max_point=max_point,
            latest_point=latest_point,
        )

        self.logger.info(
            "Generated BTC graph with %s evenly spaced sample point(s) at %s",
            len(graph_points),
            self.output_path,
        )

        return str(self.output_path)

    def _build_graph_points(self, records: list[BTCPriceRecord]) -> list[GraphPoint]:
        sorted_records = sorted(records, key=lambda record: record.scheduled_at)

        return [
            self.GraphPoint(
                scheduled_at=record.scheduled_at,
                collected_at=record.collected_at,
                price_usd=record.price_usd,
            )
            for record in sorted_records
        ]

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

    def _write_graph_metadata(
        self,
        *,
        sample_count: int,
        min_point: GraphPoint,
        max_point: GraphPoint,
        latest_point: GraphPoint,
    ) -> None:
        metadata = {
            "output_file": str(self.output_path),
            "sample_count": sample_count,
            "x_axis_mode": "equal_sample_positions",
            "timestamp_display_mode": "labels_only",
            "rolling_average_window": self.rolling_average_window,
            "use_step_chart": self.use_step_chart,
            "min_price_record": self._graph_point_to_metadata(min_point),
            "max_price_record": self._graph_point_to_metadata(max_point),
            "latest_price_record": self._graph_point_to_metadata(latest_point),
        }

        self.logger.info("Saving graph metadata to %s", self.metadata_output_path)
        self.metadata_output_path.write_text(
            json.dumps(metadata, indent=4),
            encoding="utf-8",
        )
        self.logger.info("Wrote graph metadata to %s", self.metadata_output_path)

    @staticmethod
    def _graph_point_to_metadata(point: GraphPoint) -> dict[str, Any]:
        return {
            "scheduled_at": point.scheduled_at.isoformat(timespec="seconds"),
            "collected_at": point.collected_at.isoformat(timespec="seconds"),
            "timestamp": point.scheduled_at.isoformat(timespec="seconds"),
            "price_usd": point.price_usd,
        }

    @staticmethod
    def _annotate_point(axis: Any, x_position: int, price: float, label: str, color: str) -> None:
        axis.scatter([x_position], [price], color=color, s=35, zorder=4)
        axis.annotate(
            f"{label}: ${price:,.2f}",
            xy=(x_position, price),
            xytext=(10, 10),
            textcoords="offset points",
            fontsize=8,
            color=color,
            bbox={"boxstyle": "round,pad=0.2", "fc": "white", "ec": color, "alpha": 0.85},
        )

    def _configure_time_axis(self, axis: Any, graph_points: list[GraphPoint]) -> None:
        if not graph_points:
            return

        total_points = len(graph_points)
        axis.set_xlim(-0.5, total_points - 0.5)

        max_ticks = min(8, total_points)
        if max_ticks <= 1:
            tick_positions = [0]
        else:
            step = max(1, (total_points - 1) // (max_ticks - 1))
            tick_positions = list(range(0, total_points, step))
            if tick_positions[-1] != total_points - 1:
                tick_positions.append(total_points - 1)

        tick_labels = [
            graph_points[position].scheduled_at.strftime("%Y-%m-%d\n%H:%M:%S")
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

    def _normalize_records(self, records: list[Any]) -> list[BTCPriceRecord]:
        return [self._normalize_record(record) for record in records]

    def _normalize_record(self, record: Any) -> BTCPriceRecord:
        if isinstance(record, BTCPriceRecord):
            return record

        if isinstance(record, dict):
            raise ValueError("GraphGenerator expects BTCPriceRecord objects, not raw dictionaries")

        scheduled_at_value = getattr(record, "scheduled_at", None)
        timestamp_value = (
            scheduled_at_value
            if scheduled_at_value is not None
            else getattr(record, "timestamp", None)
        )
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