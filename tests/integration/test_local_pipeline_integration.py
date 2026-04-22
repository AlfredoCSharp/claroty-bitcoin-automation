from __future__ import annotations

from datetime import datetime, timezone

import pytest

from api.bitcoin_client import BTCClient
from bl.bitcoin_service import BTCService
from utils.file_handler import FileHandler
from utils.graph_generator import GraphGenerator


@pytest.mark.live_api
@pytest.mark.timeout(20)
@pytest.mark.testcase(
    title="Local pipeline creates JSON and graph artifacts from one live sample",
    action="Collect one live BTC record, save it through the real FileHandler, and generate a graph through the real GraphGenerator without sending email.",
    expected_result="The integration should create the JSON file, create the graph PNG, return the graph path, and allow the maximum stored price to be queried successfully.",
)
def test_local_pipeline_creates_json_and_graph_artifacts_from_a_live_sample(temp_dir, live_btc_payload) -> None:
    json_path = temp_dir / "btc_prices.json"
    graph_path = temp_dir / "btc_graph.png"
    file_handler = FileHandler(output_file=json_path)
    service = BTCService(
        client=BTCClient(max_retries=2, retry_delay_seconds=1),
        file_handler=file_handler,
        now_provider=lambda: datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
    )

    record = service.collect_single_record()
    service.save_record(record)

    generator = GraphGenerator(input_file=json_path, output_file=graph_path, file_handler=file_handler)
    generated_graph = generator.generate_graph()

    assert json_path.exists()
    assert generated_graph == str(graph_path)
    assert graph_path.exists()
    assert file_handler.get_max_price() > 0
