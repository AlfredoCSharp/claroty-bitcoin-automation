from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
import json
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


@pytest.mark.testcase(
    title="Graph generator fails when the source JSON file is missing",
    action="Run GraphGenerator.generate_graph() with an input path that does not exist.",
    expected_result="The graph generator should raise FileNotFoundError before attempting to render a chart.",
)
def test_graph_missing_input(temp_dir) -> None:
    json_path = temp_dir / "missing_file.json"
    graph_path = temp_dir / "bitcoin_graph.png"

    generator = GraphGenerator(input_file=json_path, output_file=graph_path)

    with pytest.raises(FileNotFoundError):
        generator.generate_graph()


@pytest.mark.testcase(
    title="Graph generator rejects empty datasets",
    action="Create an empty BTC JSON file and then generate a graph from it.",
    expected_result="The graph generator should raise ValueError indicating that no records were found.",
)
def test_graph_no_records(temp_dir) -> None:
    json_path = temp_dir / "bitcoin_prices.json"
    graph_path = temp_dir / "bitcoin_graph.png"
    FileHandler(output_file=json_path).save_records([])

    generator = GraphGenerator(input_file=json_path, output_file=graph_path)

    with pytest.raises(ValueError, match="No records found"):
        generator.generate_graph()


@pytest.mark.testcase(
    title="Graph generator creates an output file from unsorted domain records",
    action="Provide unsorted BTCPriceRecord objects through the file handler and generate the graph artifact.",
    expected_result="The graph generator should sort the data, create the PNG file, create metadata, and return the output path.",
)
def test_graph_unsorted_records(temp_dir) -> None:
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


@pytest.mark.testcase(
    title="Graph generator accepts record-like objects with ISO timestamp strings",
    action="Provide record-like objects whose timestamps are ISO strings and generate the graph.",
    expected_result="The graph generator should parse the timestamps successfully and produce the graph output file.",
)
def test_graph_record_like_iso(temp_dir) -> None:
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


@pytest.mark.testcase(
    title="Graph generator allows duplicate timestamps in the dataset",
    action="Generate a graph from records that share the same timestamp but have different prices.",
    expected_result="The graph generator should still create the graph and metadata without raising an error.",
)
def test_graph_duplicate_timestamps(temp_dir) -> None:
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


@pytest.mark.testcase(
    title="Graph generator preserves equal sample positions for irregularly timed records",
    action="Generate a graph from records that share a scheduled second and leave a later second empty.",
    expected_result="The graph metadata should reflect equal sample-position plotting, keep the original sample count, and preserve source min and latest record details without bucket normalization.",
)
def test_graph_normalized_slots(temp_dir) -> None:
    graph_path = temp_dir / "bitcoin_graph.png"
    records = [
        BTCPriceRecord(
            scheduled_at=datetime(2026, 4, 19, 10, 0, 0, 100000, tzinfo=timezone.utc),
            collected_at=datetime(2026, 4, 19, 10, 0, 0, 500000, tzinfo=timezone.utc),
            price_usd=50000.0,
        ),
        BTCPriceRecord(
            scheduled_at=datetime(2026, 4, 19, 10, 0, 0, 900000, tzinfo=timezone.utc),
            collected_at=datetime(2026, 4, 19, 10, 0, 1, tzinfo=timezone.utc),
            price_usd=50020.0,
        ),
        BTCPriceRecord(
            scheduled_at=datetime(2026, 4, 19, 10, 0, 2, tzinfo=timezone.utc),
            collected_at=datetime(2026, 4, 19, 10, 0, 2, 300000, tzinfo=timezone.utc),
            price_usd=50100.0,
        ),
    ]
    generator = GraphGenerator(
        input_file=temp_dir / "unused.json",
        output_file=graph_path,
        file_handler=DummyFileHandler(records),
    )

    generator.generate_graph()

    metadata = json.loads(generator.metadata_output_path.read_text(encoding="utf-8"))
    assert metadata["sample_count"] == 3
    assert metadata["x_axis_mode"] == "equal_sample_positions"
    assert metadata["timestamp_display_mode"] == "labels_only"
    assert metadata["use_step_chart"] is True
    assert metadata["min_price_record"]["scheduled_at"] == "2026-04-19T10:00:00+00:00"
    assert metadata["min_price_record"]["collected_at"] == "2026-04-19T10:00:00+00:00"
    assert metadata["min_price_record"]["price_usd"] == 50000.0
    assert metadata["latest_price_record"]["scheduled_at"] == "2026-04-19T10:00:02+00:00"
    assert metadata["latest_price_record"]["collected_at"] == "2026-04-19T10:00:02+00:00"
    assert metadata["latest_price_record"]["price_usd"] == 50100.0
    assert metadata["max_price_record"]["scheduled_at"] == "2026-04-19T10:00:02+00:00"
    assert metadata["max_price_record"]["price_usd"] == 50100.0


@pytest.mark.testcase(
    title="Graph generator reports the configured rolling-average smoothing window",
    action="Generate a graph with an explicit rolling-average window enabled.",
    expected_result="The metadata should record the configured smoothing window without affecting graph generation.",
)
def test_graph_rolling_average(temp_dir) -> None:
    graph_path = temp_dir / "bitcoin_graph.png"
    records = [
        BTCPriceRecord(timestamp=datetime(2026, 4, 19, 10, 0, 0, tzinfo=timezone.utc), price_usd=50000.0),
        BTCPriceRecord(timestamp=datetime(2026, 4, 19, 10, 0, 1, tzinfo=timezone.utc), price_usd=50010.0),
        BTCPriceRecord(timestamp=datetime(2026, 4, 19, 10, 0, 2, tzinfo=timezone.utc), price_usd=50020.0),
    ]
    generator = GraphGenerator(
        input_file=temp_dir / "unused.json",
        output_file=graph_path,
        file_handler=DummyFileHandler(records),
        rolling_average_window=2,
    )

    result = generator.generate_graph()

    metadata = json.loads(generator.metadata_output_path.read_text(encoding="utf-8"))
    assert result == str(graph_path)
    assert metadata["rolling_average_window"] == 2


@pytest.mark.testcase(
    title="Graph generator rejects records that are missing timestamps",
    action="Generate a graph from a record-like object whose timestamp is None.",
    expected_result="The graph generator should raise ValueError indicating that the timestamp is missing.",
)
def test_graph_missing_timestamp(temp_dir) -> None:
    graph_path = temp_dir / "bitcoin_graph.png"
    records = [DummyRecord(timestamp=None, price_usd=50000.0)]
    generator = GraphGenerator(
        input_file=temp_dir / "unused.json",
        output_file=graph_path,
        file_handler=DummyFileHandler(records),
    )

    with pytest.raises(ValueError, match="timestamp"):
        generator.generate_graph()


@pytest.mark.testcase(
    title="Graph generator rejects records that are missing prices",
    action="Generate a graph from a record-like object whose price_usd is None.",
    expected_result="The graph generator should raise ValueError indicating that price_usd is missing.",
)
def test_graph_missing_price(temp_dir) -> None:
    graph_path = temp_dir / "bitcoin_graph.png"
    records = [DummyRecord(timestamp="2026-04-19T10:00:00+00:00", price_usd=None)]
    generator = GraphGenerator(
        input_file=temp_dir / "unused.json",
        output_file=graph_path,
        file_handler=DummyFileHandler(records),
    )

    with pytest.raises(ValueError, match="price_usd"):
        generator.generate_graph()


@pytest.mark.testcase(
    title="Graph generator rejects raw dictionaries instead of domain-style records",
    action="Provide plain dictionaries to the graph generator instead of BTCPriceRecord or record-like objects.",
    expected_result="The graph generator should raise ValueError explaining that BTCPriceRecord-style objects are required.",
)
def test_graph_rejects_dicts(temp_dir) -> None:
    graph_path = temp_dir / "bitcoin_graph.png"
    records = [{"timestamp": "2026-04-19T10:00:00+00:00", "price_usd": 50000.0}]
    generator = GraphGenerator(
        input_file=temp_dir / "unused.json",
        output_file=graph_path,
        file_handler=DummyFileHandler(records),
    )

    with pytest.raises(ValueError, match="BTCPriceRecord objects"):
        generator.generate_graph()


@pytest.mark.testcase(
    title="Graph generator rejects invalid ISO timestamp strings",
    action="Provide a record-like object whose timestamp is not a valid ISO 8601 string.",
    expected_result="The graph generator should raise ValueError indicating that the timestamp is invalid.",
)
def test_graph_bad_timestamp(temp_dir) -> None:
    graph_path = temp_dir / "bitcoin_graph.png"
    records = [DummyRecord(timestamp="not-a-timestamp", price_usd=50000.0)]
    generator = GraphGenerator(
        input_file=temp_dir / "unused.json",
        output_file=graph_path,
        file_handler=DummyFileHandler(records),
    )

    with pytest.raises(ValueError, match="invalid ISO timestamp"):
        generator.generate_graph()


@pytest.mark.testcase(
    title="Graph generator rejects non-finite price values",
    action="Provide a record-like object whose price is infinite and attempt to render the graph.",
    expected_result="The graph generator should raise ValueError because graph input prices must be finite numeric values.",
)
def test_graph_nonfinite_price(temp_dir) -> None:
    graph_path = temp_dir / "bitcoin_graph.png"
    records = [DummyRecord(timestamp="2026-04-19T10:00:00+00:00", price_usd=float("inf"))]
    generator = GraphGenerator(
        input_file=temp_dir / "unused.json",
        output_file=graph_path,
        file_handler=DummyFileHandler(records),
    )

    with pytest.raises(ValueError, match="Invalid record for graph generation"):
        generator.generate_graph()


@pytest.mark.testcase(
    title="Graph generator propagates invalid persisted file data errors",
    action="Write invalid BTC record data to disk and call GraphGenerator.generate_graph() using the real FileHandler path.",
    expected_result="The graph generator should surface FileHandlerError instead of hiding the invalid file-data failure.",
)
def test_graph_bad_persisted_data(temp_dir) -> None:
    json_path = temp_dir / "bitcoin_prices.json"
    graph_path = temp_dir / "bitcoin_graph.png"
    json_path.write_text('[{"timestamp": "bad", "price_usd": 1}]', encoding="utf-8")

    generator = GraphGenerator(input_file=json_path, output_file=graph_path)

    with pytest.raises(FileHandlerError):
        generator.generate_graph()


@pytest.mark.testcase(
    title="Graph metadata min, max, and latest values match the source data",
    action="Generate a graph from a known dataset and inspect the written metadata JSON.",
    expected_result="The metadata should report min, max, and latest records using the exact source timestamps and prices selected by the current graph implementation.",
)
def test_graph_metadata_min_max_latest_match_source_data(temp_dir) -> None:
    graph_path = temp_dir / "bitcoin_graph.png"
    records = [
        BTCPriceRecord(timestamp=datetime(2026, 4, 19, 10, 0, tzinfo=timezone.utc), price_usd=50100.0),
        BTCPriceRecord(timestamp=datetime(2026, 4, 19, 10, 1, tzinfo=timezone.utc), price_usd=49950.0),
        BTCPriceRecord(timestamp=datetime(2026, 4, 19, 10, 2, tzinfo=timezone.utc), price_usd=50300.0),
    ]
    generator = GraphGenerator(
        input_file=temp_dir / "unused.json",
        output_file=graph_path,
        file_handler=DummyFileHandler(records),
    )

    generator.generate_graph()

    metadata = json.loads(generator.metadata_output_path.read_text(encoding="utf-8"))
    assert metadata["sample_count"] == 3
    assert metadata["min_price_record"]["scheduled_at"] == "2026-04-19T10:01:00+00:00"
    assert metadata["min_price_record"]["price_usd"] == 49950.0
    assert metadata["max_price_record"]["scheduled_at"] == "2026-04-19T10:02:00+00:00"
    assert metadata["max_price_record"]["price_usd"] == 50300.0
    assert metadata["latest_price_record"]["scheduled_at"] == "2026-04-19T10:02:00+00:00"
    assert metadata["latest_price_record"]["price_usd"] == 50300.0


@pytest.mark.testcase(
    title="Graph uses equal sample positions instead of real-time distance on the x-axis",
    action="Generate a graph from records separated by uneven real-world time gaps and inspect the metadata JSON.",
    expected_result="The metadata should explicitly report equal sample-position plotting so the graph does not visually space points by elapsed real time.",
)
def test_graph_uses_equal_sample_positions_not_real_time_distance(temp_dir) -> None:
    graph_path = temp_dir / "bitcoin_graph.png"
    records = [
        BTCPriceRecord(timestamp=datetime(2026, 4, 19, 10, 0, tzinfo=timezone.utc), price_usd=50000.0),
        BTCPriceRecord(timestamp=datetime(2026, 4, 19, 10, 15, tzinfo=timezone.utc), price_usd=50150.0),
        BTCPriceRecord(timestamp=datetime(2026, 4, 19, 11, 0, tzinfo=timezone.utc), price_usd=50300.0),
    ]
    generator = GraphGenerator(
        input_file=temp_dir / "unused.json",
        output_file=graph_path,
        file_handler=DummyFileHandler(records),
    )

    generator.generate_graph()

    metadata = json.loads(generator.metadata_output_path.read_text(encoding="utf-8"))
    assert metadata["x_axis_mode"] == "equal_sample_positions"
    assert metadata["timestamp_display_mode"] == "labels_only"
    assert metadata["sample_count"] == 3


@pytest.mark.testcase(
    title="Graph generator creates an exam-like one-hour graph",
    action="Generate a graph from sixty one-minute BTC samples representing a one-hour collection window.",
    expected_result="The graph generator should create the PNG and metadata successfully for a realistic one-hour assignment-style dataset.",
)
def test_graph_creates_exam_like_one_hour_graph(temp_dir) -> None:
    graph_path = temp_dir / "bitcoin_graph.png"
    records = [
        BTCPriceRecord(
            timestamp=datetime(2026, 4, 19, 10, minute, tzinfo=timezone.utc),
            price_usd=50000.0 + (minute * 12.5),
        )
        for minute in range(60)
    ]
    generator = GraphGenerator(
        input_file=temp_dir / "unused.json",
        output_file=graph_path,
        file_handler=DummyFileHandler(records),
        rolling_average_window=5,
    )

    result = generator.generate_graph()

    metadata = json.loads(generator.metadata_output_path.read_text(encoding="utf-8"))
    assert result == str(graph_path)
    assert graph_path.exists()
    assert graph_path.stat().st_size > 0
    assert generator.metadata_output_path.exists()
    assert metadata["sample_count"] == 60
    assert metadata["rolling_average_window"] == 5
    assert metadata["latest_price_record"]["scheduled_at"] == "2026-04-19T10:59:00+00:00"
