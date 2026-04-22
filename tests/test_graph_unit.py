from __future__ import annotations

from datetime import datetime, timezone

import pytest

from models.btc_price_record import BTCPriceRecord
from utils.file_handler import FileHandler
from utils.graph import GraphGenerator


@pytest.mark.unit
def test_graph_generator_creates_non_empty_png_from_multiple_points(temp_dir) -> None:
    json_path = temp_dir / "btc_prices.json"
    graph_path = temp_dir / "btc_graph.png"
    file_handler = FileHandler(output_file=json_path)
    file_handler.save_records(
        [
            BTCPriceRecord(timestamp=datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc), price_usd=50000.12),
            BTCPriceRecord(timestamp=datetime(2026, 4, 22, 10, 1, 0, tzinfo=timezone.utc), price_usd=50020.12),
            BTCPriceRecord(timestamp=datetime(2026, 4, 22, 10, 2, 0, tzinfo=timezone.utc), price_usd=50040.12),
        ]
    )
    generator = GraphGenerator(input_file=json_path, output_file=graph_path, file_handler=file_handler)

    result = generator.generate_graph()

    assert result == str(graph_path)
    assert graph_path.exists()
    assert graph_path.stat().st_size > 0


@pytest.mark.unit
def test_graph_generator_handles_minimal_valid_dataset(temp_dir) -> None:
    json_path = temp_dir / "btc_prices.json"
    graph_path = temp_dir / "btc_graph.png"
    file_handler = FileHandler(output_file=json_path)
    file_handler.save_records(
        [BTCPriceRecord(timestamp=datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc), price_usd=50000.12)]
    )
    generator = GraphGenerator(input_file=json_path, output_file=graph_path, file_handler=file_handler)

    generator.generate_graph()

    assert graph_path.exists()


@pytest.mark.unit
def test_graph_generator_raises_for_empty_dataset(temp_dir) -> None:
    json_path = temp_dir / "btc_prices.json"
    graph_path = temp_dir / "btc_graph.png"
    file_handler = FileHandler(output_file=json_path)
    file_handler.save_records([])
    generator = GraphGenerator(input_file=json_path, output_file=graph_path, file_handler=file_handler)

    with pytest.raises(ValueError, match="No records found"):
        generator.generate_graph()
