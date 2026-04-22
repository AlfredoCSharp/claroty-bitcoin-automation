from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

import pytest

from models.btc_price_record import BTCPriceRecord
from utils.file_handler import FileHandler, FileHandlerError
from utils.graph_generator import GraphGenerator


@dataclass
class DummyRecord:
    timestamp: object
    price_usd: object | None = None


class DummyFileHandler:
    def __init__(self, records: list[object], output_path: str | Path = "dummy.json") -> None:
        self._records = records
        self.output_path = Path(output_path)

    def load_records(self) -> list[object]:
        return list(self._records)


def test_generate_graph_raises_when_input_file_missing(temp_dir) -> None:
    json_path = temp_dir / "missing_file.json"
    graph_path = temp_dir / "bitcoin_graph.png"

    generator = GraphGenerator(input_file=json_path, output_file=graph_path)

    with pytest.raises(FileNotFoundError):
        generator.generate_graph()


def test_generate_graph_raises_when_no_records_exist(temp_dir) -> None:
    json_path = temp_dir / "bitcoin_prices.json"
    graph_path = temp_dir / "bitcoin_graph.png"
    FileHandler(output_file=json_path).save_records([])

    generator = GraphGenerator(input_file=json_path, output_file=graph_path)

    with pytest.raises(ValueError, match="No records found"):
        generator.generate_graph()


def test_generate_graph_creates_output_file_from_sorted_domain_records(temp_dir) -> None:
    graph_path = temp_dir / "bitcoin_graph.png"
    unsorted_records = [
        BTCPriceRecord(timestamp=datetime(2026, 4, 19, 10, 2, tzinfo=timezone.utc), price_usd=52000.0),
        BTCPriceRecord(timestamp=datetime(2026, 4, 19, 10, 0, tzinfo=timezone.utc), price_usd=50000.0),
        BTCPriceRecord(timestamp=datetime(2026, 4, 19, 10, 1, tzinfo=timezone.utc), price_usd=51000.0),
    ]
    generator = GraphGenerator(
        input_file=temp_dir / "unused.json",
        output_file=graph_path,
        file_handler=DummyFileHandler(unsorted_records),
    )

    result = generator.generate_graph()

    assert graph_path.exists()
    assert graph_path.stat().st_size > 0
    assert generator.metadata_output_path.exists()
    assert result == str(graph_path)


def test_generate_graph_accepts_iso_timestamp_strings_from_record_like_objects(temp_dir) -> None:
    graph_path = temp_dir / "bitcoin_graph.png"
    records = [
        DummyRecord(timestamp="2026-04-19T10:00:00+00:00", price_usd=50000.0),
        DummyRecord(timestamp="2026-04-19T10:01:00+00:00", price_usd=51000.0),
    ]
    generator = GraphGenerator(
        input_file=temp_dir / "unused.json",
        output_file=graph_path,
        file_handler=DummyFileHandler(records),
    )

    result = generator.generate_graph()

    assert graph_path.exists()
    assert result == str(graph_path)


def test_generate_graph_allows_duplicate_timestamps(temp_dir) -> None:
    graph_path = temp_dir / "bitcoin_graph.png"
    records = [
        BTCPriceRecord(timestamp=datetime(2026, 4, 19, 10, 0, tzinfo=timezone.utc), price_usd=50000.0),
        BTCPriceRecord(timestamp=datetime(2026, 4, 19, 10, 0, tzinfo=timezone.utc), price_usd=50010.0),
    ]
    generator = GraphGenerator(
        input_file=temp_dir / "unused.json",
        output_file=graph_path,
        file_handler=DummyFileHandler(records),
    )

    result = generator.generate_graph()

    assert result == str(graph_path)
    assert generator.metadata_output_path.exists()


def test_generate_graph_raises_when_record_is_missing_timestamp(temp_dir) -> None:
    graph_path = temp_dir / "bitcoin_graph.png"
    records = [DummyRecord(timestamp=None, price_usd=50000.0)]
    generator = GraphGenerator(
        input_file=temp_dir / "unused.json",
        output_file=graph_path,
        file_handler=DummyFileHandler(records),
    )

    with pytest.raises(ValueError, match="timestamp"):
        generator.generate_graph()


def test_generate_graph_raises_when_record_is_missing_price(temp_dir) -> None:
    graph_path = temp_dir / "bitcoin_graph.png"
    records = [DummyRecord(timestamp="2026-04-19T10:00:00+00:00", price_usd=None)]
    generator = GraphGenerator(
        input_file=temp_dir / "unused.json",
        output_file=graph_path,
        file_handler=DummyFileHandler(records),
    )

    with pytest.raises(ValueError, match="price_usd"):
        generator.generate_graph()


def test_generate_graph_rejects_raw_dictionaries(temp_dir) -> None:
    graph_path = temp_dir / "bitcoin_graph.png"
    records = [{"timestamp": "2026-04-19T10:00:00+00:00", "price_usd": 50000.0}]
    generator = GraphGenerator(
        input_file=temp_dir / "unused.json",
        output_file=graph_path,
        file_handler=DummyFileHandler(records),
    )

    with pytest.raises(ValueError, match="BTCPriceRecord objects"):
        generator.generate_graph()


def test_generate_graph_raises_on_invalid_iso_timestamp(temp_dir) -> None:
    graph_path = temp_dir / "bitcoin_graph.png"
    records = [DummyRecord(timestamp="not-a-timestamp", price_usd=50000.0)]
    generator = GraphGenerator(
        input_file=temp_dir / "unused.json",
        output_file=graph_path,
        file_handler=DummyFileHandler(records),
    )

    with pytest.raises(ValueError, match="invalid ISO timestamp"):
        generator.generate_graph()


def test_generate_graph_raises_on_non_finite_price(temp_dir) -> None:
    graph_path = temp_dir / "bitcoin_graph.png"
    records = [DummyRecord(timestamp="2026-04-19T10:00:00+00:00", price_usd=float("inf"))]
    generator = GraphGenerator(
        input_file=temp_dir / "unused.json",
        output_file=graph_path,
        file_handler=DummyFileHandler(records),
    )

    with pytest.raises(ValueError, match="Invalid record for graph generation"):
        generator.generate_graph()


def test_generate_graph_propagates_invalid_file_data(temp_dir) -> None:
    json_path = temp_dir / "bitcoin_prices.json"
    graph_path = temp_dir / "bitcoin_graph.png"
    json_path.write_text('[{"timestamp": "bad", "price_usd": 1}]', encoding="utf-8")

    generator = GraphGenerator(input_file=json_path, output_file=graph_path)

    with pytest.raises(FileHandlerError):
        generator.generate_graph()
