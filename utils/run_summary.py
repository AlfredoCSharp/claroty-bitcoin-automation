from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Any


def build_run_summary_path(output_file: str | Path) -> Path:
    """Return the run-summary path for a JSON output file."""

    output_path = Path(output_file)
    return output_path.with_name(f"{output_path.stem}_run_summary.json")


def write_run_summary(
    *,
    output_file: str | Path,
    status: str,
    started_at: datetime,
    finished_at: datetime,
    duration_seconds: float,
    interval_seconds: float,
    records_collected: int,
    graph_path: str | Path | None = None,
    graph_metadata_path: str | Path | None = None,
    max_price: float | None = None,
    error: str | None = None,
) -> Path:
    """Persist a structured summary for a single application run."""

    summary_path = build_run_summary_path(output_file)
    payload: dict[str, Any] = {
        "status": status,
        "started_at": started_at.isoformat(timespec="seconds"),
        "finished_at": finished_at.isoformat(timespec="seconds"),
        "duration_seconds": duration_seconds,
        "duration_minutes": round(duration_seconds / 60, 4),
        "interval_seconds": interval_seconds,
        "records_collected": records_collected,
        "output_file": str(output_file),
        "graph_path": str(graph_path) if graph_path else None,
        "graph_metadata_path": str(graph_metadata_path) if graph_metadata_path else None,
        "max_price": max_price,
        "error": error,
    }
    summary_path.parent.mkdir(parents=True, exist_ok=True)
    summary_path.write_text(json.dumps(payload, indent=4), encoding="utf-8")
    return summary_path
