from __future__ import annotations

from datetime import datetime, timezone

import pytest

from models.btc_price_record import BTCPriceRecord, BTCPriceRecordValidationError
from utils.file_handler import FileHandler
from utils.graph import GraphGenerator


@pytest.mark.unit
def test_regression_appending_records_does_not_overwrite_existing_entries(temp_dir) -> None:
    output_path = temp_dir / "btc_prices.json"
    handler = FileHandler(output_file=output_path)
    first = BTCPriceRecord(timestamp=datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc), price_usd=50000.12)
    second = BTCPriceRecord(timestamp=datetime(2026, 4, 22, 10, 1, 0, tzinfo=timezone.utc), price_usd=50010.12)

    handler.save_records([first])
    combined_records = handler.load_records()
    combined_records.append(second)
    handler.save_records(combined_records)

    assert handler.load_records() == [first, second]


@pytest.mark.unit
def test_regression_graph_generation_supports_single_valid_point(temp_dir) -> None:
    output_path = temp_dir / "btc_prices.json"
    graph_path = temp_dir / "btc_graph.png"
    handler = FileHandler(output_file=output_path)
    handler.save_records(
        [BTCPriceRecord(timestamp=datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc), price_usd=50000.12)]
    )

    generator = GraphGenerator(input_file=output_path, output_file=graph_path, file_handler=handler)
    generator.generate_graph()

    assert graph_path.exists()


@pytest.mark.unit
def test_regression_invalid_payload_parsing_fails_cleanly() -> None:
    with pytest.raises(BTCPriceRecordValidationError, match="invalid BTC price amount"):
        BTCPriceRecord.from_api_payload(
            {"data": {"amount": "not-a-number"}},
            timestamp=datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        )
