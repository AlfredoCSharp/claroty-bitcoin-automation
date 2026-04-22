from __future__ import annotations

import json
import logging
import re
import shutil
import uuid
from datetime import datetime
from pathlib import Path
from typing import Any

import pytest


REPORT_ARTIFACTS_DIR = Path("report_artifacts")


def _format_json(value: Any) -> str:
    try:
        return json.dumps(value, indent=4, sort_keys=True, default=str)
    except TypeError:
        return str(value)


def _slugify_nodeid(nodeid: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", nodeid)


def _write_response_artifact(item: pytest.Item, response_json: Any, request_timestamp: datetime) -> Path:
    REPORT_ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)
    timestamp_for_filename = request_timestamp.strftime("%Y-%m-%d_%H-%M-%S")
    artifact_path = REPORT_ARTIFACTS_DIR / (
        f"{_slugify_nodeid(item.nodeid)}_{timestamp_for_filename}_response.json"
    )
    artifact_path.write_text(_format_json(response_json), encoding="utf-8")
    return artifact_path


@pytest.fixture
def temp_dir() -> Path:
    path = Path("tests") / "_tmp" / str(uuid.uuid4())
    path.mkdir(parents=True, exist_ok=True)
    yield path
    shutil.rmtree(path, ignore_errors=True)


@pytest.fixture
def report_payloads(request: pytest.FixtureRequest):
    def _attach(
        *,
        request_json: Any | None = None,
        response_json: Any | None = None,
        note: str | None = None,
        request_timestamp: datetime | None = None,
    ) -> None:
        request.node.request_json = request_json
        request.node.response_json = response_json
        request.node.report_note = note
        request.node.request_timestamp = request_timestamp or datetime.now().astimezone()

    return _attach


@pytest.fixture
def attach_caplog(caplog: pytest.LogCaptureFixture):
    attached_loggers: list[logging.Logger] = []

    def _attach(logger_name: str, level: int = logging.INFO) -> pytest.LogCaptureFixture:
        logger = logging.getLogger(logger_name)
        logger.addHandler(caplog.handler)
        logger.setLevel(min(logger.level, level) if logger.level else level)
        attached_loggers.append(logger)
        caplog.set_level(level)
        return caplog

    yield _attach

    for logger in attached_loggers:
        logger.removeHandler(caplog.handler)


def pytest_sessionstart(session: pytest.Session) -> None:
    shutil.rmtree(REPORT_ARTIFACTS_DIR, ignore_errors=True)


def pytest_collection_modifyitems(config: pytest.Config, items: list[pytest.Item]) -> None:
    for item in items:
        path_parts = item.path.parts
        if "tests" not in path_parts:
            continue

        if "unit" in path_parts:
            item.add_marker(pytest.mark.unit)
        elif "integration" in path_parts:
            item.add_marker(pytest.mark.integration)
        elif "e2e" in path_parts:
            item.add_marker(pytest.mark.e2e)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo[object]):
    outcome = yield
    report = outcome.get_result()

    extras = list(getattr(report, "extras", []))
    pytest_html = item.config.pluginmanager.getplugin("html")

    if pytest_html and report.when == "call":
        request_json = getattr(item, "request_json", None)
        response_json = getattr(item, "response_json", None)
        report_note = getattr(item, "report_note", None)
        request_timestamp = getattr(item, "request_timestamp", None)

        if request_json is not None:
            extras.append(pytest_html.extras.text(_format_json(request_json), name="Request JSON"))
        if response_json is not None:
            extras.append(pytest_html.extras.text(_format_json(response_json), name="Response JSON"))
            if isinstance(request_timestamp, datetime):
                artifact_path = _write_response_artifact(item, response_json, request_timestamp)
                link_name = f"API Response {request_timestamp.strftime('%Y-%m-%d %H:%M:%S')}"
                extras.append(pytest_html.extras.url(artifact_path.as_posix(), name=link_name))
        if report_note:
            extras.append(pytest_html.extras.text(report_note, name="Notes"))

    report.extras = extras
