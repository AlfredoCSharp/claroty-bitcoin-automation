from __future__ import annotations

from datetime import datetime, timezone

from models.btc_price_record import BTCPriceRecord
from utils.file_handler import FileHandler
from utils.graph_generator import GraphGenerator


def test_file_handler_and_graph_generator_work_together_with_real_files(temp_dir) -> None:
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
