from __future__ import annotations

from datetime import datetime, timezone

import pytest

from models.btc_price_record import BTCPriceRecord
from utils.file_handler import FileHandler, FileHandlerError
from utils.graph_generator import GraphGenerator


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


def test_generate_graph_creates_output_file(temp_dir) -> None:
    json_path = temp_dir / "bitcoin_prices.json"
    graph_path = temp_dir / "bitcoin_graph.png"
    handler = FileHandler(output_file=json_path)
    handler.save_records([
        BTCPriceRecord(timestamp=datetime(2026, 4, 19, 10, 0, tzinfo=timezone.utc), price_usd=50000.0),
        BTCPriceRecord(timestamp=datetime(2026, 4, 19, 10, 1, tzinfo=timezone.utc), price_usd=51000.0),
        BTCPriceRecord(timestamp=datetime(2026, 4, 19, 10, 2, tzinfo=timezone.utc), price_usd=52000.0),
    ])

    generator = GraphGenerator(input_file=json_path, output_file=graph_path, file_handler=handler)
    result = generator.generate_graph()

    assert graph_path.exists()
    assert result == str(graph_path)


def test_generate_graph_propagates_invalid_file_data(temp_dir) -> None:
    json_path = temp_dir / "bitcoin_prices.json"
    graph_path = temp_dir / "bitcoin_graph.png"
    json_path.write_text('[{"timestamp": "bad", "price_usd": 1}]', encoding="utf-8")

    generator = GraphGenerator(input_file=json_path, output_file=graph_path)

    with pytest.raises(FileHandlerError):
        generator.generate_graph()
