from __future__ import annotations

import json
from datetime import datetime, timezone

import pytest

import main
from api.bitcoin_client import BTCClient
from bl.bitcoin_service import BTCService
from utils.file_handler import FileHandler
from utils.graph_generator import GraphGenerator


class FakeResponse:
    def __init__(self, amount: str) -> None:
        self.status_code = 200
        self._payload = {
            "data": {
                "base": "BTC",
                "currency": "USD",
                "amount": amount,
            }
        }

    def raise_for_status(self) -> None:
        return None

    def json(self) -> dict[str, dict[str, str]]:
        return self._payload


class RecordingHTTPSession:
    def __init__(self) -> None:
        self.calls: list[tuple[str, int]] = []
        self._counter = 0

    def get(self, url: str, timeout: int) -> FakeResponse:
        self.calls.append((url, timeout))
        self._counter += 1
        return FakeResponse(amount=f"{50000 + self._counter:.2f}")


@pytest.mark.integration
@pytest.mark.testcase(
    title="Assignment workflow collects BTC/USD prices each minute for one hour and generates the graph",
    action="Run the collection loop with a real BTC client using a fake HTTP GET session, persist each minute-sample to JSON for one hour, and then generate the graph from the saved dataset.",
    expected_result="The workflow should perform HTTP GET requests to the BTC endpoint, save 60 BTC/USD records to JSON at one-minute intervals, and generate a non-empty BPI graph artifact at the end.",
)
def test_assignment_requirement_workflow(temp_dir) -> None:
    output_file = temp_dir / "btc_prices_assignment_requirement.json"
    graph_file = temp_dir / "btc_graph_assignment_requirement.png"
    start_time = datetime(2026, 4, 25, 10, 0, tzinfo=timezone.utc)
    session = RecordingHTTPSession()
    client = BTCClient(session=session, max_retries=1, timeout_seconds=10)
    file_handler = FileHandler(output_file=output_file)
    service = BTCService(
        client=client,
        file_handler=file_handler,
        now_provider=lambda: start_time,
    )

    records = main.run_collection(
        service=service,
        duration_seconds=3600,
        interval_seconds=60,
        logger=main.get_logger("assignment_requirement_workflow_test"),
        sleep_func=lambda _: None,
        now_provider=lambda: start_time,
    )

    generator = GraphGenerator(
        input_file=output_file,
        output_file=graph_file,
        file_handler=file_handler,
    )
    generated_graph = generator.generate_graph()

    persisted_records = json.loads(output_file.read_text(encoding="utf-8"))

    assert len(session.calls) == 60
    assert all(call[0] == BTCClient.BASE_URL for call in session.calls)
    assert len(records) == 60
    assert len(persisted_records) == 60
    assert persisted_records[0]["scheduled_at"] == "2026-04-25T10:00:00+00:00"
    assert persisted_records[-1]["scheduled_at"] == "2026-04-25T10:59:00+00:00"
    assert graph_file.exists()
    assert graph_file.stat().st_size > 0
    assert generated_graph == str(graph_file)
