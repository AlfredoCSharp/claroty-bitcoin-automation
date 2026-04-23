from __future__ import annotations

from pathlib import Path

import pytest

import main


@pytest.mark.e2e
@pytest.mark.manual
@pytest.mark.live_api
@pytest.mark.timeout(20)
def test_manual_end_to_end_workflow_runs_with_real_api_and_email_if_configured(
    monkeypatch: pytest.MonkeyPatch,
    temp_dir,
    email_configuration_present,
    live_btc_payload,
) -> None:
    if not email_configuration_present:
        pytest.skip("Manual E2E email workflow requires configured SMTP credentials in the environment.")

    output_file = temp_dir / "btc_prices_manual_e2e.json"
    monkeypatch.setattr(main, "build_output_filename", lambda timestamp=None: str(output_file))

    result = main.main(
        [
            "--duration", "5",
            "--duration-unit", "seconds",
            "--interval", "1",
            "--interval-unit", "seconds",
        ]
    )

    assert result == 0
    assert output_file.exists()
    assert Path("btc_graph.png").exists()
