from __future__ import annotations

import json
import logging
import os
import re
import shutil
import uuid
from datetime import datetime
from html import escape
from pathlib import Path
from typing import Any

import pytest

from api.bitcoin_client import BTCClient, BTCClientError
from utils.logger import APP_LOGGER_NAME


REPORT_ARTIFACTS_DIR = Path("report_artifacts")


def _get_test_run_dir() -> Path | None:
    run_dir = os.getenv("TEST_RUN_DIR")
    return Path(run_dir) if run_dir else None


def _get_report_artifacts_dir() -> Path:
    run_dir = _get_test_run_dir()
    if run_dir:
        return run_dir / "report_artifacts"
    return REPORT_ARTIFACTS_DIR


def _format_json(value: Any) -> str:
    try:
        return json.dumps(value, indent=4, sort_keys=True, default=str)
    except TypeError:
        return str(value)


def _slugify_nodeid(nodeid: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", nodeid)


def _write_response_artifact(item: pytest.Item, response_json: Any, request_timestamp: datetime) -> Path:
    artifacts_dir = _get_report_artifacts_dir()
    artifacts_dir.mkdir(parents=True, exist_ok=True)
    timestamp_for_filename = request_timestamp.strftime("%Y-%m-%d_%H-%M-%S")
    artifact_path = artifacts_dir / (
        f"{_slugify_nodeid(item.nodeid)}_{timestamp_for_filename}_response.json"
    )
    artifact_path.write_text(_format_json(response_json), encoding="utf-8")
    return artifact_path


def _write_log_artifact(item: pytest.Item, log_output: str, request_timestamp: datetime) -> Path:
    artifacts_dir = _get_report_artifacts_dir()
    artifacts_dir.mkdir(parents=True, exist_ok=True)
    timestamp_for_filename = request_timestamp.strftime("%Y-%m-%d_%H-%M-%S")
    artifact_path = artifacts_dir / (
        f"{_slugify_nodeid(item.nodeid)}_{timestamp_for_filename}_logs.txt"
    )
    artifact_path.write_text(log_output, encoding="utf-8")
    return artifact_path


def _write_issue_bundle(
    *,
    item: pytest.Item,
    report: pytest.TestReport,
    request_timestamp: datetime,
    test_type: str,
    actions: str,
    expected_result: str,
    actual_result: str,
    log_output: str,
    request_json: Any | None,
    response_json: Any | None,
) -> dict[str, Path]:
    artifacts_dir = _get_report_artifacts_dir()
    bundle_dir = artifacts_dir / f"{_slugify_nodeid(item.nodeid)}_{request_timestamp.strftime('%Y-%m-%d_%H-%M-%S')}"
    bundle_dir.mkdir(parents=True, exist_ok=True)

    bug_report_payload = {
        "test_name": item.nodeid,
        "test_type": test_type,
        "outcome": report.outcome,
        "actions": actions,
        "expected_result": expected_result,
        "actual_result": actual_result,
        "request_json": request_json,
        "response_json": response_json,
        "application_logs": log_output,
        "failure_details": getattr(report, "longreprtext", "") if report.failed else "",
    }

    markdown_lines = [
        f"# Test Report: {item.nodeid}",
        "",
        f"- Test Type: {test_type}",
        f"- Outcome: {report.outcome}",
        "",
        "## Actions",
        actions,
        "",
        "## Expected Result",
        expected_result,
        "",
        "## Actual Result",
        actual_result,
        "",
        "## Application Logs",
        "```text",
        log_output,
        "```",
    ]

    if request_json is not None:
        markdown_lines.extend([
            "",
            "## Request JSON",
            "```json",
            _format_json(request_json),
            "```",
        ])
    if response_json is not None:
        markdown_lines.extend([
            "",
            "## Response JSON",
            "```json",
            _format_json(response_json),
            "```",
        ])
    if report.failed:
        markdown_lines.extend([
            "",
            "## Failure Details",
            "```text",
            getattr(report, "longreprtext", ""),
            "```",
        ])

    markdown_path = bundle_dir / "bug_report.md"
    markdown_path.write_text("\n".join(markdown_lines), encoding="utf-8")

    json_path = bundle_dir / "bug_report.json"
    json_path.write_text(json.dumps(bug_report_payload, indent=4, default=str), encoding="utf-8")

    summary_path = bundle_dir / "copy_paste_summary.txt"
    summary_path.write_text(
        "\n".join([
            f"Test: {item.nodeid}",
            f"Test Type: {test_type}",
            f"Outcome: {report.outcome}",
            f"Actions: {actions}",
            f"Expected Result: {expected_result}",
            f"Actual Result: {actual_result}",
        ]),
        encoding="utf-8",
    )

    logs_path = bundle_dir / "application_logs.txt"
    logs_path.write_text(log_output, encoding="utf-8")

    if request_json is not None:
        (bundle_dir / "request.json").write_text(_format_json(request_json), encoding="utf-8")
    if response_json is not None:
        (bundle_dir / "response.json").write_text(_format_json(response_json), encoding="utf-8")

    return {
        "bundle_dir": bundle_dir,
        "markdown": markdown_path,
        "json": json_path,
        "summary": summary_path,
        "logs": logs_path,
    }


def _infer_actions(item: pytest.Item) -> str:
    if item.get_closest_marker("mock_data"):
        return f"Run mock-data scenario for `{item.nodeid}` to validate simulated edge cases or failure handling."
    if item.get_closest_marker("live_api") and item.get_closest_marker("e2e"):
        return f"Run end-to-end workflow for `{item.nodeid}` through `main(argv=...)` using the real Coinbase API while keeping only non-API external boundaries controlled."
    if item.get_closest_marker("live_api") and item.get_closest_marker("integration"):
        return f"Run local integration scenario for `{item.nodeid}` using real Coinbase API data plus real local component collaboration."
    if item.get_closest_marker("live_api") and item.get_closest_marker("unit"):
        return f"Run focused unit scenario for `{item.nodeid}` using live Coinbase API data and local assertions."
    if item.get_closest_marker("unit"):
        return f"Run isolated unit scenario for `{item.nodeid}` with mocked or dummy dependencies."
    if item.get_closest_marker("integration"):
        return f"Run local integration scenario for `{item.nodeid}` using real component collaboration and local files."
    if item.get_closest_marker("e2e"):
        return f"Run end-to-end workflow for `{item.nodeid}` through `main(argv=...)` while mocking only external boundaries."
    if item.get_closest_marker("stress"):
        return f"Run repeated stress scenario for `{item.nodeid}` using configurable iterations, duration, and sleep controls."
    return f"Execute `{item.nodeid}`."


def _infer_expected_result(item: pytest.Item) -> str:
    if item.get_closest_marker("mock_data"):
        return "The simulated scenario should produce the expected behavior, logs, or exception handling without calling the live API."
    if item.get_closest_marker("live_api"):
        return "The test should successfully use live Coinbase BTC data and still satisfy the local assertions and artifact checks."
    if item.get_closest_marker("unit"):
        return "The unit under test should return the expected result or raise the expected exception, and all assertions should pass."
    if item.get_closest_marker("integration"):
        return "The connected local components should interact correctly and produce the expected local artifacts or persisted data."
    if item.get_closest_marker("e2e"):
        return "The end-to-end workflow should complete the expected path with correct side effects, generated files, and mocked external interactions."
    if item.get_closest_marker("stress"):
        return "The repeated local workload should complete within the configured limits and still produce valid persisted outputs."
    return "The test assertions should succeed for the exercised scenario."


def _infer_actual_result(item: pytest.Item, report: pytest.TestReport) -> str:
    response_json = getattr(item, "response_json", None)
    if report.failed:
        return "FAIL: The scenario failed. Review the traceback and expanded application logs for the exact cause."
    if response_json is not None:
        return "PASS: The scenario passed and produced attached response data."
    return "PASS: The scenario passed and all assertions completed successfully."


def _infer_test_type(item: pytest.Item) -> str:
    if item.get_closest_marker("mock_data"):
        return "mock_data"
    if item.get_closest_marker("unit"):
        return "unit"
    if item.get_closest_marker("integration"):
        return "integration"
    if item.get_closest_marker("e2e"):
        return "e2e"
    if item.get_closest_marker("stress"):
        return "stress"
    return "unclassified"


def _append_report_section(report: pytest.TestReport, title: str, content: str) -> None:
    report.sections.append((title, content))


def _results_table_html(label: str, value: str) -> str:
    escaped_label = escape(label)
    escaped_value = escape(value)
    return (
        f"<div><strong>{escaped_label}:</strong></div>"
        f"<pre style='white-space: pre-wrap; margin: 0.35rem 0 0;'>{escaped_value}</pre>"
    )


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--run-stress",
        action="store_true",
        default=os.getenv("RUN_STRESS_TESTS", "").strip().lower() in {"1", "true", "yes"},
        help="Run tests marked as stress.",
    )
    parser.addoption(
        "--include-mock-data",
        action="store_true",
        default=os.getenv("INCLUDE_MOCK_DATA", "").strip().lower() in {"1", "true", "yes"},
        help="Legacy compatibility flag. Mock-data tests now run by default.",
    )
    parser.addoption(
        "--test-iterations",
        action="store",
        default=os.getenv("TEST_ITERATIONS", "5"),
        help="Iteration count for configurable tests such as stress scenarios.",
    )
    parser.addoption(
        "--test-duration-seconds",
        action="store",
        default=os.getenv("TEST_DURATION_SECONDS", "0"),
        help="Optional duration budget in seconds for configurable loop-based tests.",
    )
    parser.addoption(
        "--test-sleep-interval",
        action="store",
        default=os.getenv("TEST_SLEEP_INTERVAL", "0"),
        help="Optional sleep interval in seconds for configurable tests.",
    )


@pytest.fixture
def temp_dir(request: pytest.FixtureRequest) -> Path:
    run_dir = _get_test_run_dir()
    if run_dir:
        path = run_dir / "generated" / _slugify_nodeid(request.node.nodeid)
    else:
        path = Path("tests") / "_tmp" / str(uuid.uuid4())
    path.mkdir(parents=True, exist_ok=True)
    yield path
    if not run_dir:
        shutil.rmtree(path, ignore_errors=True)


@pytest.fixture
def test_iterations(pytestconfig: pytest.Config) -> int:
    return int(pytestconfig.getoption("--test-iterations"))


@pytest.fixture
def test_duration_seconds(pytestconfig: pytest.Config) -> float:
    return float(pytestconfig.getoption("--test-duration-seconds"))


@pytest.fixture
def test_sleep_interval(pytestconfig: pytest.Config) -> float:
    return float(pytestconfig.getoption("--test-sleep-interval"))


@pytest.fixture(scope="session")
def live_btc_payload() -> dict[str, Any]:
    client = BTCClient(max_retries=2, retry_delay_seconds=1)
    try:
        payload = client.get_spot_price_payload()
    except BTCClientError as exc:
        pytest.skip(f"Live Coinbase API is unavailable for this run: {exc}")

    if not isinstance(payload, dict):
        pytest.skip("Live Coinbase API returned a non-dictionary payload.")

    return payload


@pytest.fixture
def report_payloads(request: pytest.FixtureRequest):
    def _attach(
        *,
        request_json: Any | None = None,
        response_json: Any | None = None,
        note: str | None = None,
        request_timestamp: datetime | None = None,
        actions: str | None = None,
        expected_result: str | None = None,
        actual_result: str | None = None,
    ) -> None:
        request.node.request_json = request_json
        request.node.response_json = response_json
        request.node.report_note = note
        request.node.request_timestamp = request_timestamp or datetime.now().astimezone()
        request.node.report_actions = actions
        request.node.expected_result = expected_result
        request.node.actual_result = actual_result

    return _attach


@pytest.fixture
def attach_caplog(caplog: pytest.LogCaptureFixture):
    adjusted_loggers: list[tuple[logging.Logger, int]] = []

    def _attach(logger_name: str, level: int = logging.INFO) -> pytest.LogCaptureFixture:
        logger = logging.getLogger(logger_name)
        adjusted_loggers.append((logger, logger.level))
        logger.setLevel(min(logger.level, level) if logger.level else level)
        caplog.set_level(level)
        return caplog

    yield _attach

    for logger, previous_level in adjusted_loggers:
        logger.setLevel(previous_level)


@pytest.fixture(autouse=True)
def capture_app_logs_for_report(request: pytest.FixtureRequest, caplog: pytest.LogCaptureFixture):
    app_logger = logging.getLogger(APP_LOGGER_NAME)
    app_logger.addHandler(caplog.handler)
    caplog.set_level(logging.INFO)

    request.node.report_actions = getattr(request.node, "report_actions", None) or _infer_actions(request.node)
    request.node.expected_result = getattr(request.node, "expected_result", None) or _infer_expected_result(request.node)

    yield

    app_logger.removeHandler(caplog.handler)


def pytest_sessionstart(session: pytest.Session) -> None:
    shutil.rmtree(_get_report_artifacts_dir(), ignore_errors=True)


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
        elif "stress" in path_parts:
            item.add_marker(pytest.mark.stress)

        if item.get_closest_marker("stress") and not config.getoption("--run-stress"):
            item.add_marker(pytest.mark.skip(reason="stress tests require --run-stress"))


def pytest_html_results_table_header(cells: list[Any]) -> None:
    cells[:] = [
        cells[0],
        "<th>Test Name</th>",
        "<th>Test Type</th>",
        "<th>Action</th>",
        "<th>Expected Result</th>",
        "<th>Actual Result</th>",
        cells[-1],
    ]


def pytest_html_results_table_row(report: pytest.TestReport, cells: list[Any]) -> None:
    test_type = getattr(report, "test_type", "")
    action = getattr(report, "report_actions", "")
    expected_result = getattr(report, "expected_result", "")
    actual_result = getattr(report, "actual_result", "")
    cells[:] = [
        cells[0],
        f"<td>{report.nodeid}</td>",
        f"<td>{test_type}</td>",
        f"<td>{action}</td>",
        f"<td>{expected_result}</td>",
        f"<td>{actual_result}</td>",
        cells[-1],
    ]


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
        test_type = _infer_test_type(item)
        report_actions = getattr(item, "report_actions", None) or _infer_actions(item)
        expected_result = getattr(item, "expected_result", None) or _infer_expected_result(item)
        actual_result = getattr(item, "actual_result", None) or _infer_actual_result(item, report)
        report.test_type = test_type
        report.report_actions = str(report_actions)
        report.expected_result = str(expected_result)
        report.actual_result = str(actual_result)
        caplog_fixture = item.funcargs.get("caplog")
        captured_logs = caplog_fixture.text.strip() if caplog_fixture else ""

        log_output = captured_logs or "No application logs were emitted during this test."
        artifact_timestamp = request_timestamp if isinstance(request_timestamp, datetime) else datetime.now().astimezone()
        issue_bundle = _write_issue_bundle(
            item=item,
            report=report,
            request_timestamp=artifact_timestamp,
            test_type=test_type,
            actions=str(report_actions),
            expected_result=str(expected_result),
            actual_result=str(actual_result),
            log_output=log_output,
            request_json=request_json,
            response_json=response_json,
        )
        extras.append(pytest_html.extras.html(_results_table_html("Actions", str(report_actions))))
        extras.append(pytest_html.extras.html(_results_table_html("Expected Result", str(expected_result))))
        extras.append(pytest_html.extras.html(_results_table_html("Actual Result", str(actual_result))))
        extras.append(pytest_html.extras.url(issue_bundle["markdown"].resolve().as_uri(), name="Bug Report"))
        extras.append(pytest_html.extras.url(issue_bundle["json"].resolve().as_uri(), name="Bug Report JSON"))
        extras.append(pytest_html.extras.url(issue_bundle["summary"].resolve().as_uri(), name="Copy Summary"))

        _append_report_section(report, "Actions", str(report_actions))
        _append_report_section(report, "Expected Result", str(expected_result))
        _append_report_section(report, "Actual Result", str(actual_result))
        _append_report_section(report, "Application Logs", log_output)

        if request_json is not None:
            _append_report_section(report, "Request JSON", _format_json(request_json))
        if response_json is not None:
            _append_report_section(report, "Response JSON", _format_json(response_json))
            artifact_path = _write_response_artifact(item, response_json, artifact_timestamp)
            link_name = f"API Response {artifact_timestamp.strftime('%Y-%m-%d %H:%M:%S')}"
            extras.append(pytest_html.extras.url(artifact_path.resolve().as_uri(), name=link_name))
        if report_note:
            _append_report_section(report, "Notes", str(report_note))

    report.extras = extras
