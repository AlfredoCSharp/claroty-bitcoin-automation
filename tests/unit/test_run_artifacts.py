from __future__ import annotations

import os
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace

import pytest

import tests.conftest as pytest_conftest
from utils.run_artifacts import create_run_output_dir


@pytest.mark.unit
def test_create_run_output_dir_creates_timestamped_folder(temp_dir) -> None:
    timestamp = datetime(2026, 4, 26, 10, 2, 52, tzinfo=timezone.utc)

    run_dir = create_run_output_dir(temp_dir, timestamp=timestamp)

    assert run_dir == temp_dir / "2026-04-26_10-02-52"
    assert run_dir.exists()
    assert run_dir.is_dir()


@pytest.mark.unit
def test_pytest_html_report_path_uses_test_run_dir(monkeypatch: pytest.MonkeyPatch, temp_dir) -> None:
    run_dir = temp_dir / "test_runs" / "2026-04-26_10-02-52"
    monkeypatch.setenv("TEST_RUN_DIR", str(run_dir))
    config = SimpleNamespace(option=SimpleNamespace(htmlpath="report.html"))

    html_path = pytest_conftest._get_html_report_path(config)

    assert html_path == run_dir / "report.html"


@pytest.mark.unit
def test_ensure_test_run_dir_sets_environment(monkeypatch: pytest.MonkeyPatch, temp_dir) -> None:
    expected_run_dir = temp_dir / "test_runs" / "2026-04-26_10-02-52"
    monkeypatch.delenv("TEST_RUN_DIR", raising=False)
    monkeypatch.setattr(
        pytest_conftest,
        "create_run_output_dir",
        lambda base_dir=Path("test_runs"), **kwargs: expected_run_dir,
    )

    run_dir = pytest_conftest._ensure_test_run_dir()

    assert run_dir == expected_run_dir
    assert Path(os.environ["TEST_RUN_DIR"]) == expected_run_dir
    assert expected_run_dir.exists()
