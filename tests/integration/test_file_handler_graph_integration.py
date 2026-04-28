from __future__ import annotations

from datetime import datetime, timezone

import pytest

from models.btc_price_record import BTCPriceRecord
from utils.file_handler import FileHandler
from utils.graph_generator import GraphGenerator


@pytest.mark.testcase(
    title="File storage and graph generation work together with real files",
    action="Persist unsorted BTC domain records to a real JSON file and then generate a graph from that same file using the real graph generator.",
    expected_result="The integration should create a non-empty graph PNG, create graph metadata, and return the configured output path.",
)
def test_file_graph_integration(temp_dir) -> None:
    json_path = temp_dir / "btc_prices.json"
    graph_path = temp_dir / "btc_graph.png"
    file_handler = FileHandler(output_file=json_path)
    file_handler.save_records([
        BTCPriceRecord(timestamp=datetime(2026, 4, 22, 10, 2, tzinfo=timezone.utc), price_usd=50200.0),
        BTCPriceRecord(timestamp=datetime(2026, 4, 22, 10, 0, tzinfo=timezone.utc), price_usd=50000.0),
        BTCPriceRecord(timestamp=datetime(2026, 4, 22, 10, 1, tzinfo=timezone.utc), price_usd=50100.0),
    ])

    generator = GraphGenerator(input_file=json_path, output_file=graph_path, file_handler=file_handler)

    result = generator.generate_graph()

    assert result == str(graph_path)
    assert graph_path.exists()
    assert graph_path.stat().st_size > 0
    assert generator.metadata_output_path.exists()


@pytest.mark.integration
def test_file_handler_and_graph_generator_integrate_correctly(temp_dir) -> None:
    json_path = temp_dir / "btc_prices_integration.json"
    graph_path = temp_dir / "btc_graph_integration.png"
    file_handler = FileHandler(output_file=json_path)
    file_handler.save_records([
        BTCPriceRecord(timestamp=datetime(2026, 4, 22, 10, 2, tzinfo=timezone.utc), price_usd=50200.0),
        BTCPriceRecord(timestamp=datetime(2026, 4, 22, 10, 0, tzinfo=timezone.utc), price_usd=50000.0),
        BTCPriceRecord(timestamp=datetime(2026, 4, 22, 10, 1, tzinfo=timezone.utc), price_usd=50100.0),
    ])

    generator = GraphGenerator(input_file=json_path, output_file=graph_path, file_handler=file_handler)
    result = generator.generate_graph()

    assert result == str(graph_path)
    assert graph_path.exists()
    assert graph_path.stat().st_size > 0
    assert generator.metadata_output_path.exists()
