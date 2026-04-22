from __future__ import annotations

from datetime import datetime, timedelta, timezone

import pytest

from api.btc_client import BTCClient
from bl.btc_service import BTCService
from utils.file_handler import FileHandler
from utils.graph import GraphGenerator


@pytest.mark.smoke
@pytest.mark.integration
@pytest.mark.live_api
@pytest.mark.timeout(20)
def test_smoke_happy_path_fetches_real_price_and_generates_graph(temp_dir) -> None:
    json_path = temp_dir / "btc_prices_smoke.json"
    graph_path = temp_dir / "btc_graph_smoke.png"
    file_handler = FileHandler(output_file=json_path)
    timestamps = iter(
        [
            datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
            datetime(2026, 4, 22, 10, 1, 0, tzinfo=timezone.utc),
        ]
    )
    service = BTCService(
        client=BTCClient(max_retries=2, retry_delay_seconds=1),
        file_handler=file_handler,
        now_provider=lambda: next(timestamps),
    )

    try:
        first_record = service.collect_single_record()
    except Exception as exc:
        pytest.skip(f"Live Coinbase API is unavailable for this run: {exc}")

    second_record = first_record.__class__(
        timestamp=first_record.timestamp + timedelta(minutes=1),
        price_usd=first_record.price_usd,
    )
    service.save_record(first_record)
    service.save_record(second_record)
    graph_generator = GraphGenerator(input_file=json_path, output_file=graph_path, file_handler=file_handler)

    generated_graph = graph_generator.generate_graph()

    assert first_record.price_usd > 0
    assert json_path.exists()
    assert generated_graph == str(graph_path)
    assert graph_path.exists()
    assert file_handler.get_max_price() == first_record.price_usd
