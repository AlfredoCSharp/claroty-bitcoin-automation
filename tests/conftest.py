from __future__ import annotations

import json
import shutil
import uuid
from pathlib import Path
from typing import Any

import pytest


def _format_json(value: Any) -> str:
    try:
        return json.dumps(value, indent=4, sort_keys=True, default=str)
    except TypeError:
        return str(value)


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
    ) -> None:
        request.node.request_json = request_json
        request.node.response_json = response_json
        request.node.report_note = note

    return _attach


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

        if request_json is not None:
            extras.append(pytest_html.extras.text(_format_json(request_json), name="Request JSON"))
        if response_json is not None:
            extras.append(pytest_html.extras.text(_format_json(response_json), name="Response JSON"))
        if report_note:
            extras.append(pytest_html.extras.text(report_note, name="Notes"))

    report.extras = extras
