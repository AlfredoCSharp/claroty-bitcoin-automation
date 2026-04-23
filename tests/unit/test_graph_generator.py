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
def test_graph_generator_raises_when_input_file_is_missing(temp_dir) -> None:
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
def test_graph_generator_raises_when_no_records_exist_in_the_input_file(temp_dir) -> None:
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
def test_graph_generator_creates_output_file_from_unsorted_domain_records(temp_dir) -> None:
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
def test_graph_generator_accepts_record_like_objects_with_iso_timestamp_strings(temp_dir) -> None:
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
def test_graph_generator_allows_duplicate_timestamps_in_the_dataset(temp_dir) -> None:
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
    title="Graph generator averages prices within one-second buckets and preserves missing seconds",
    action="Generate a graph from records that share a scheduled second and leave a later second empty.",
    expected_result="The graph metadata should report one-second bucket aggregation, preserve the missing second in the time range, and use averaged bucket prices.",
)
def test_graph_generator_buckets_by_scheduled_second_and_preserves_missing_seconds(temp_dir) -> None:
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
    assert metadata["bucket_count"] == 2
    assert metadata["missing_bucket_count"] == 1
    assert metadata["normalized_slot_count"] == 3
    assert metadata["forward_filled_slot_count"] == 1
    assert metadata["normalized_slot_interval_seconds"] == 1
    assert metadata["first_normalized_slot"] == "2026-04-19T10:00:00+00:00"
    assert metadata["last_normalized_slot"] == "2026-04-19T10:00:02+00:00"
    assert metadata["min_price_record"]["scheduled_at"] == "2026-04-19T10:00:00+00:00"
    assert metadata["min_price_record"]["collected_at"] == "2026-04-19T10:00:01+00:00"
    assert metadata["min_price_record"]["price_usd"] == 50010.0
    assert metadata["min_price_record"]["sample_count"] == 2


@pytest.mark.testcase(
    title="Graph generator reports the configured rolling-average smoothing window",
    action="Generate a graph with an explicit rolling-average window enabled.",
    expected_result="The metadata should record the configured smoothing window without affecting graph generation.",
)
def test_graph_generator_supports_optional_rolling_average_smoothing(temp_dir) -> None:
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
def test_graph_generator_raises_when_a_record_is_missing_timestamp(temp_dir) -> None:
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
def test_graph_generator_raises_when_a_record_is_missing_price(temp_dir) -> None:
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
def test_graph_generator_rejects_raw_dictionaries_as_input_records(temp_dir) -> None:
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
def test_graph_generator_raises_on_invalid_iso_timestamp_strings(temp_dir) -> None:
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
def test_graph_generator_raises_on_non_finite_price_values(temp_dir) -> None:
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
def test_graph_generator_propagates_invalid_persisted_file_data_errors(temp_dir) -> None:
    json_path = temp_dir / "bitcoin_prices.json"
    graph_path = temp_dir / "bitcoin_graph.png"
    json_path.write_text('[{"timestamp": "bad", "price_usd": 1}]', encoding="utf-8")

    generator = GraphGenerator(input_file=json_path, output_file=graph_path)

    with pytest.raises(FileHandlerError):
        generator.generate_graph()
