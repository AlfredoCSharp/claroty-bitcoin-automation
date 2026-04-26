from __future__ import annotations

from datetime import datetime
from pathlib import Path


def create_run_output_dir(
    base_dir: str | Path = "test_runs",
    *,
    timestamp: datetime | None = None,
) -> Path:
    """Create and return a timestamped artifact directory for one run."""

    current_time = timestamp or datetime.now().astimezone()
    run_dir = Path(base_dir) / current_time.strftime("%Y-%m-%d_%H-%M-%S")
    run_dir.mkdir(parents=True, exist_ok=True)
    return run_dir
