from __future__ import annotations

import time
from datetime import datetime, timedelta, timezone

import pytest

from api.bitcoin_client import BTCClient
from bl.bitcoin_service import BTCService
from utils.file_handler import FileHandler
from utils.graph_generator import GraphGenerator


@pytest.mark.live_api
@pytest.mark.timeout(20)
@pytest.mark.testcase(
    title="Stress run repeatedly collects live data and still generates artifacts",
    action="Collect live BTC records repeatedly under the configured iteration or duration limits, persist them locally, and generate a graph at the end of the run.",
    expected_result="The stress scenario should complete at least one iteration, create the JSON and graph artifacts, return the graph path, and preserve a positive maximum price.",
)
def test_stress_run_collects_live_records_and_generates_output_artifacts(
    temp_dir,
    live_btc_payload,
    test_iterations: int,
    test_duration_seconds: float,
    test_sleep_interval: float,
) -> None:
    json_path = temp_dir / "btc_data_stress.json"
    graph_path = temp_dir / "btc_price_graph.png"
    file_handler = FileHandler(output_file=json_path)

    counter = {"value": 0}

    def now_provider() -> datetime:
        base = datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc)
        value = base + timedelta(seconds=counter["value"])
        counter["value"] += 1
        return value

    service = BTCService(
        client=BTCClient(max_retries=2, retry_delay_seconds=1),
        file_handler=file_handler,
        now_provider=now_provider,
    )

    end_time = time.perf_counter() + test_duration_seconds if test_duration_seconds > 0 else None
    iterations_completed = 0

    while iterations_completed < test_iterations:
        if end_time is not None and time.perf_counter() >= end_time:
            break

        record = service.collect_single_record()
        service.save_record(record)
        iterations_completed += 1

        if test_sleep_interval > 0:
            time.sleep(test_sleep_interval)

    generator = GraphGenerator(input_file=json_path, output_file=graph_path, file_handler=file_handler)
    generated_graph = generator.generate_graph()

    assert iterations_completed > 0
    assert json_path.exists()
    assert graph_path.exists()
    assert generated_graph == str(graph_path)
    assert file_handler.get_max_price() > 0
