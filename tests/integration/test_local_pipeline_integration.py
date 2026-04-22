from __future__ import annotations

from datetime import datetime, timezone

from bl.bitcoin_service import BTCService
from utils.file_handler import FileHandler
from utils.graph_generator import GraphGenerator


class FakeClient:
    def __init__(self, amount: str) -> None:
        self.amount = amount

    def get_spot_price_payload(self) -> dict[str, dict[str, str]]:
        return {"data": {"amount": self.amount}}


def test_local_pipeline_creates_json_and_graph_without_external_services(temp_dir) -> None:
    json_path = temp_dir / "btc_prices.json"
    graph_path = temp_dir / "btc_graph.png"
    file_handler = FileHandler(output_file=json_path)
    service = BTCService(
        client=FakeClient("50500.0"),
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
    assert file_handler.get_max_price() == 50500.0
