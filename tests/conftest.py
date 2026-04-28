from __future__ import annotations

import json
import logging
import os
import re
import shutil
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from html import escape
from pathlib import Path
from threading import Event, Thread
from typing import Any

import pytest

from api.bitcoin_client import BTCClient, BTCClientError
from bl.bitcoin_service import BTCService, BTCServiceError
from models.btc_price_record import BTCPriceRecord
from utils.email_sender import EmailConfigurationError, EmailDeliveryError, EmailSender
from utils.file_handler import FileHandler
from utils.graph_generator import GraphGenerator
from utils.logger import APP_LOGGER_NAME, CONSOLE_HANDLER_NAME
from utils.run_artifacts import create_run_output_dir


REPORT_ARTIFACTS_DIR = Path("report_artifacts")
TYPE_ORDER = {
    "unit": 0,
    "integration": 1,
    "smoke": 2,
    "e2e": 3,
    "live": 4,
    "stress": 5,
    "manual": 6,
    "mock_data": 7,
    "unclassified": 8,
}
_CURRENT_TERMINAL_SECTION: str | None = None
_PYTEST_BTC_SUMMARY_HTML = ""
DEFAULT_PYTEST_BTC_COLLECTION_INTERVAL_SECONDS = 10.0


@contextmanager
def _suppress_app_console_logs():
    """Keep pytest's end-of-run summary readable while preserving file logging."""

    app_logger = logging.getLogger(APP_LOGGER_NAME)
    console_handlers = [
        handler
        for handler in app_logger.handlers
        if getattr(handler, "name", "") == CONSOLE_HANDLER_NAME
    ]
    previous_levels = [handler.level for handler in console_handlers]

    for handler in console_handlers:
        handler.setLevel(logging.CRITICAL + 1)

    try:
        yield
    finally:
        for handler, previous_level in zip(console_handlers, previous_levels):
            handler.setLevel(previous_level)


class PytestBTCSessionCollector:
    """Collect BTC prices in the background for the full pytest session."""

    def __init__(self, *, output_dir: Path, interval_seconds: float) -> None:
        self.output_dir = output_dir
        self.interval_seconds = max(1.0, float(interval_seconds))
        run_label = datetime.now(timezone.utc).strftime("%Y-%m-%d_%H-%M-%S")
        self.output_file = self.output_dir / f"pytest_btc_prices_{run_label}.json"
        self.graph_path = self.output_dir / f"pytest_btc_graph_{run_label}.png"
        self.file_handler = FileHandler(output_file=self.output_file)
        self.service = BTCService(
            client=BTCClient(timeout_seconds=5, max_retries=1, retry_delay_seconds=0),
            file_handler=self.file_handler,
        )
        self.stop_event = Event()
        self._thread: Thread | None = None
        self.errors: list[str] = []

    def start(self) -> None:
        self.output_dir.mkdir(parents=True, exist_ok=True)
        logging.getLogger(APP_LOGGER_NAME).info(
            "Starting pytest BTC session collector with interval %.2f seconds",
            self.interval_seconds,
        )
        self._capture_sample()
        self._thread = Thread(target=self._run, name="pytest-btc-session-collector", daemon=True)
        self._thread.start()

    def stop(self) -> None:
        self.stop_event.set()
        if self._thread is not None:
            self._thread.join(timeout=max(5.0, self.interval_seconds + 2.0))
        logging.getLogger(APP_LOGGER_NAME).info("Stopped pytest BTC session collector")

    def build_artifacts(self) -> dict[str, Any]:
        records = self.file_handler.load_records()
        if not records:
            fallback_source = Path(os.getenv("PYTEST_BTC_FALLBACK_FILE", "btc_prices.json"))
            if fallback_source.exists():
                fallback_handler = FileHandler(output_file=fallback_source)
                fallback_records = fallback_handler.load_records()
                if fallback_records:
                    graph_generator = GraphGenerator(
                        input_file=fallback_source,
                        output_file=self.graph_path,
                        file_handler=fallback_handler,
                    )
                    generated_graph_path = graph_generator.generate_graph()
                    max_record = max(fallback_records, key=lambda record: record.price_usd)
                    fallback_note = (
                        f"Live BTC collection produced no records; generated graph from fallback dataset: {fallback_source}"
                    )
                    error_text = self.errors[-1] if self.errors else fallback_note
                    if self.errors:
                        error_text = f"{error_text} | {fallback_note}"
                    return {
                        "records_collected": len(fallback_records),
                        "output_file": str(fallback_source),
                        "graph_path": generated_graph_path,
                        "graph_metadata_path": str(graph_generator.metadata_output_path),
                        "max_price": max_record.price_usd,
                        "max_price_timestamp": max_record.timestamp.isoformat(timespec="seconds"),
                        "error": error_text,
                    }

            return {
                "records_collected": 0,
                "output_file": str(self.output_file),
                "graph_path": None,
                "graph_metadata_path": None,
                "max_price": None,
                "max_price_timestamp": None,
                "error": self.errors[-1] if self.errors else None,
            }

        graph_generator = GraphGenerator(
            input_file=self.output_file,
            output_file=self.graph_path,
            file_handler=self.file_handler,
        )
        generated_graph_path = graph_generator.generate_graph()
        max_record = max(records, key=lambda record: record.price_usd)
        return {
            "records_collected": len(records),
            "output_file": str(self.output_file),
            "graph_path": generated_graph_path,
            "graph_metadata_path": str(graph_generator.metadata_output_path),
            "max_price": max_record.price_usd,
            "max_price_timestamp": max_record.timestamp.isoformat(timespec="seconds"),
            "error": self.errors[-1] if self.errors else None,
        }

    def _run(self) -> None:
        while not self.stop_event.wait(self.interval_seconds):
            self._capture_sample()

    def _capture_sample(self) -> None:
        try:
            logging.getLogger(APP_LOGGER_NAME).info("Collecting BTC sample for pytest session artifacts")
            record = self.service.collect_single_record()
            self.service.save_record(record)
            logging.getLogger(APP_LOGGER_NAME).info("Collected BTC sample for pytest session artifacts")
        except (BTCClientError, BTCServiceError, OSError, ValueError) as exc:
            self.errors.append(str(exc))


def test_case(
    *,
    title: str,
    action: str,
    expected_result: str,
    actual_result: str | None = None,
):
    return pytest.mark.testcase(
        title=title,
        action=action,
        expected_result=expected_result,
        actual_result=actual_result,
    )


def _get_test_run_dir() -> Path | None:
    run_dir = os.getenv("TEST_RUN_DIR")
    return Path(run_dir) if run_dir else None


def _ensure_test_run_dir() -> Path:
    run_dir = _get_test_run_dir()
    if run_dir is None:
        run_dir = create_run_output_dir()
        os.environ["TEST_RUN_DIR"] = str(run_dir)

    run_dir.mkdir(parents=True, exist_ok=True)
    return run_dir


def _get_report_artifacts_dir() -> Path:
    run_dir = _get_test_run_dir()
    if run_dir:
        return run_dir / "report_artifacts"
    return REPORT_ARTIFACTS_DIR


def _get_results_email_dir() -> Path:
    run_dir = _get_test_run_dir()
    if run_dir:
        return run_dir
    return Path(".")


def _format_json(value: Any) -> str:
    try:
        return json.dumps(value, indent=4, sort_keys=True, default=str)
    except TypeError:
        return str(value)


def _humanize_test_name(nodeid: str) -> str:
    test_name = nodeid.split("::")[-1]
    if test_name.startswith("test_"):
        test_name = test_name[5:]
    test_name = test_name.replace("_", " ").strip()
    if not test_name:
        return nodeid
    return test_name[:1].upper() + test_name[1:]


def _get_testcase_metadata(item: pytest.Item) -> dict[str, str]:
    marker = item.get_closest_marker("testcase")
    if not marker:
        return {}
    return {
        key: str(value)
        for key, value in marker.kwargs.items()
        if value is not None
    }


def _get_display_name(item: pytest.Item) -> str:
    metadata = _get_testcase_metadata(item)
    return metadata.get("title", _humanize_test_name(item.nodeid))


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
    metadata = _get_testcase_metadata(item)
    if metadata.get("action"):
        return metadata["action"]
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
    if item.get_closest_marker("smoke"):
        return f"Run a short high-signal smoke scenario for `{item.nodeid}` using the most important workflow steps."
    if item.get_closest_marker("manual"):
        return f"Run explicit manual scenario for `{item.nodeid}` with production-like external integrations."
    if item.get_closest_marker("e2e"):
        return f"Run end-to-end workflow for `{item.nodeid}` through `main(argv=...)` while mocking only external boundaries."
    if item.get_closest_marker("stress"):
        return f"Run repeated stress scenario for `{item.nodeid}` using configurable iterations, duration, and sleep controls."
    return f"Execute `{item.nodeid}`."


def _infer_expected_result(item: pytest.Item) -> str:
    metadata = _get_testcase_metadata(item)
    if metadata.get("expected_result"):
        return metadata["expected_result"]
    if item.get_closest_marker("mock_data"):
        return "The simulated scenario should produce the expected behavior, logs, or exception handling without calling the live API."
    if item.get_closest_marker("live_api"):
        return "The test should successfully use live Coinbase BTC data and still satisfy the local assertions and artifact checks."
    if item.get_closest_marker("unit"):
        return "The unit under test should return the expected result or raise the expected exception, and all assertions should pass."
    if item.get_closest_marker("integration"):
        return "The connected local components should interact correctly and produce the expected local artifacts or persisted data."
    if item.get_closest_marker("smoke"):
        return "The critical happy path should complete quickly with the expected high-level artifacts and assertions."
    if item.get_closest_marker("manual"):
        return "The explicit manual workflow should complete only when the required real-world configuration is available."
    if item.get_closest_marker("e2e"):
        return "The end-to-end workflow should complete the expected path with correct side effects, generated files, and mocked external interactions."
    if item.get_closest_marker("stress"):
        return "The repeated local workload should complete within the configured limits and still produce valid persisted outputs."
    return "The test assertions should succeed for the exercised scenario."


def _infer_actual_result(item: pytest.Item, report: pytest.TestReport) -> str:
    metadata = _get_testcase_metadata(item)
    display_name = _get_display_name(item)
    expected_result = metadata.get("expected_result") or getattr(item, "expected_result", None)
    response_json = getattr(item, "response_json", None)
    explicit_actual_result = metadata.get("actual_result")
    if explicit_actual_result and report.passed:
        return explicit_actual_result
    if report.failed:
        return (
            f"FAIL: {display_name} did not meet the expected result. "
            "Review the traceback and expanded application logs for the exact cause."
        )
    if expected_result:
        actual_result = f"PASS: Verified expected result. {expected_result}"
        if response_json is not None:
            actual_result += " Attached response data or generated artifacts are available for review."
        return actual_result
    if response_json is not None:
        return f"PASS: {display_name} passed and produced response data or generated artifacts for review."
    return f"PASS: {display_name} passed and all assertions completed successfully."


def _infer_test_type(item: pytest.Item) -> str:
    if item.get_closest_marker("unit"):
        return "unit"
    if item.get_closest_marker("integration"):
        return "integration"
    if item.get_closest_marker("smoke"):
        return "smoke"
    if item.get_closest_marker("e2e"):
        return "e2e"
    if item.get_closest_marker("live"):
        return "live"
    if item.get_closest_marker("stress"):
        return "stress"
    if item.get_closest_marker("manual"):
        return "manual"
    if item.get_closest_marker("mock_data"):
        return "mock_data"
    return "unclassified"


def _append_report_section(report: pytest.TestReport, title: str, content: str) -> None:
    report.sections.append((title, content))


def _results_table_html(label: str, value: str) -> str:
    escaped_label = escape(label)
    escaped_value = escape(value)
    return (
        "<div class='detail-card'>"
        f"<div class='detail-card__label'>{escaped_label}</div>"
        f"<pre class='detail-card__value'>{escaped_value}</pre>"
        "</div>"
    )


def _is_results_email_enabled(config: pytest.Config) -> bool:
    if config.getoption("--disable-results-email"):
        return False
    return os.getenv("DISABLE_TEST_RESULTS_EMAIL", "").strip().lower() not in {"1", "true", "yes"}


def _should_send_results_email_for_run(config: pytest.Config) -> bool:
    if not _is_results_email_enabled(config):
        return False

    if not config.invocation_params.args:
        return True

    collected_types = getattr(config, "_collected_test_types", set())
    if "e2e" in collected_types:
        return True

    if getattr(config, "_contains_smoke_tests", False):
        return True

    markexpr = str(getattr(config.option, "markexpr", "") or "").lower()
    keyword = str(getattr(config.option, "keyword", "") or "").lower()
    if "smoke" in markexpr or "smoke" in keyword:
        return True

    for arg in config.invocation_params.args:
        if "smoke" in str(arg).lower():
            return True

    return False


def _manual_tests_are_explicitly_requested(config: pytest.Config) -> bool:
    if config.getoption("--run-manual"):
        return True

    markexpr = str(getattr(config.option, "markexpr", "") or "").lower()
    keyword = str(getattr(config.option, "keyword", "") or "").lower()
    if "manual" in markexpr or "manual" in keyword:
        return True

    for arg in config.invocation_params.args:
        lowered_arg = str(arg).lower()
        if "manual" in lowered_arg or "test_e2e_manual" in lowered_arg:
            return True

    return False


def _should_start_pytest_session_collector(config: pytest.Config) -> bool:
    if not _is_results_email_enabled(config):
        return False

    if not all(
        os.getenv(name)
        for name in ("EMAIL_SENDER", "EMAIL_PASSWORD", "EMAIL_RECEIVER", "SMTP_SERVER", "SMTP_PORT")
    ):
        return False

    if not config.invocation_params.args:
        return True

    markexpr = str(getattr(config.option, "markexpr", "") or "").lower()
    keyword = str(getattr(config.option, "keyword", "") or "").lower()
    if "e2e" in markexpr or "smoke" in markexpr or "e2e" in keyword or "smoke" in keyword:
        return True

    for arg in config.invocation_params.args:
        lowered_arg = str(arg).lower()
        if "e2e" in lowered_arg or "smoke" in lowered_arg:
            return True

    return False


def _collect_terminal_stats(config: pytest.Config) -> dict[str, int]:
    terminal_reporter = config.pluginmanager.getplugin("terminalreporter")
    if terminal_reporter is None:
        return {}

    stats: dict[str, int] = {}
    for key in ("passed", "failed", "skipped", "error", "xfailed", "xpassed", "deselected"):
        reports = terminal_reporter.stats.get(key, [])
        if reports:
            stats[key] = len(reports)
    return stats


def _build_test_results_summary(config: pytest.Config, exitstatus: int) -> dict[str, Any]:
    started_at = getattr(config, "_pytest_started_at", datetime.now().astimezone())
    finished_at = datetime.now().astimezone()
    stats = _collect_terminal_stats(config)
    total_executed = sum(stats.get(key, 0) for key in ("passed", "failed", "skipped", "error", "xfailed", "xpassed"))
    summary = {
        "exitstatus": exitstatus,
        "started_at": started_at.isoformat(timespec="seconds"),
        "finished_at": finished_at.isoformat(timespec="seconds"),
        "duration_seconds": round((finished_at - started_at).total_seconds(), 2),
        "total_executed": total_executed,
        "passed": stats.get("passed", 0),
        "failed": stats.get("failed", 0),
        "errors": stats.get("error", 0),
        "skipped": stats.get("skipped", 0),
        "xfailed": stats.get("xfailed", 0),
        "xpassed": stats.get("xpassed", 0),
        "deselected": stats.get("deselected", 0),
        "command": " ".join(str(arg) for arg in config.invocation_params.args),
    }
    return summary


def _write_test_results_summary_artifact(config: pytest.Config, summary: dict[str, Any]) -> Path:
    output_dir = _get_results_email_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    summary_path = output_dir / "pytest_results_summary.json"
    summary_path.write_text(json.dumps(summary, indent=4), encoding="utf-8")
    return summary_path


def _get_pytest_btc_collection_interval_seconds() -> float:
    raw_value = os.getenv("PYTEST_BTC_COLLECTION_INTERVAL_SECONDS", "").strip()
    if not raw_value:
        return DEFAULT_PYTEST_BTC_COLLECTION_INTERVAL_SECONDS

    try:
        return max(1.0, float(raw_value))
    except ValueError:
        return DEFAULT_PYTEST_BTC_COLLECTION_INTERVAL_SECONDS


def _format_max_btc_price(max_price: Any) -> str:
    if isinstance(max_price, (int, float)):
        return f"${float(max_price):,.2f}"
    return "Not available"


def _format_duration_for_email(duration_seconds: float) -> str:
    total_seconds = int(round(duration_seconds))
    hours, remainder = divmod(total_seconds, 3600)
    minutes, seconds = divmod(remainder, 60)

    parts: list[str] = []
    if hours:
        parts.append(f"{hours}h")
    if minutes or hours:
        parts.append(f"{minutes}m")
    parts.append(f"{seconds}s")
    return " ".join(parts)


def _get_html_report_path(config: pytest.Config) -> Path | None:
    html_path = getattr(config.option, "htmlpath", None)
    if html_path:
        candidate = Path(html_path)
        run_dir = _get_test_run_dir()
        if run_dir and not candidate.is_absolute() and candidate == Path("report.html"):
            return run_dir / candidate.name
        return candidate

    candidate = _get_results_email_dir() / "report.html"
    if candidate.exists():
        return candidate
    return None


def _get_log_file_path(config: pytest.Config) -> Path | None:
    log_file = config.getini("log_file")
    if not log_file:
        return None

    candidate = Path(log_file)
    if not candidate.is_absolute():
        candidate = Path(config.rootpath) / candidate
    return candidate


def _send_results_email(
    config: pytest.Config,
    exitstatus: int,
    summary: dict[str, Any],
    summary_path: Path,
) -> dict[str, str]:
    btc_artifacts = getattr(config, "_pytest_btc_artifacts", {}) or {}
    graph_path = btc_artifacts.get("graph_path")
    if not graph_path or not Path(graph_path).exists():
        return {
            "status": "not_sent",
            "message": "Results email not sent: BTC graph was not generated for this run.",
        }

    attachments = [Path(graph_path), summary_path]

    subject_status = "PASSED" if exitstatus == 0 else "FAILED"
    subject = f"Pytest Results {subject_status} - {summary['finished_at']}"
    max_price_timestamp = str(btc_artifacts.get("max_price_timestamp") or "Not available")
    duration_display = _format_duration_for_email(float(summary["duration_seconds"]))
    body = (
        f"Pytest finished with status {subject_status}.\n"
        f"Test run duration: {duration_display}.\n"
        f"Maximum BTC price during test run: {_format_max_btc_price(btc_artifacts.get('max_price'))}.\n"
        f"Maximum BTC price recorded at: {max_price_timestamp}.\n"
        f"Attached files: {Path(graph_path).name}, {summary_path.name}."
    )

    try:
        EmailSender().send_test_results_email(
            subject=subject,
            body=body,
            attachment_paths=[str(path) for path in attachments],
        )
    except EmailConfigurationError as exc:
        return {
            "status": "not_sent",
            "message": f"Results email not sent: {exc}",
        }
    except EmailDeliveryError as exc:
        return {
            "status": "failed",
            "message": f"Results email failed: {exc}",
        }
    else:
        recipient = os.getenv("EMAIL_RECEIVER", "configured recipient")
        return {
            "status": "sent",
            "message": f"Results email sent to {recipient}",
            "recipient": recipient,
        }


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--run-stress",
        action="store_true",
        default=os.getenv("RUN_STRESS_TESTS", "").strip().lower() in {"1", "true", "yes"},
        help="Run tests marked as stress.",
    )
    parser.addoption(
        "--run-manual",
        action="store_true",
        default=os.getenv("RUN_MANUAL_TESTS", "").strip().lower() in {"1", "true", "yes"},
        help="Run tests marked as manual even when they are not explicitly selected by marker expression.",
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
    parser.addoption(
        "--disable-results-email",
        action="store_true",
        default=False,
        help="Disable the post-run pytest results email even when SMTP settings are configured.",
    )
    parser.addoption(
        "--live-workflow-duration-seconds",
        action="store",
        default=os.getenv("LIVE_WORKFLOW_DURATION_SECONDS", "5"),
        help="Duration in seconds for the configurable live workflow E2E test.",
    )
    parser.addoption(
        "--live-workflow-interval-seconds",
        action="store",
        default=os.getenv("LIVE_WORKFLOW_INTERVAL_SECONDS", "1"),
        help="Collection interval in seconds for the configurable live workflow E2E test.",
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


@pytest.fixture
def live_workflow_duration_seconds(pytestconfig: pytest.Config) -> float:
    return float(pytestconfig.getoption("--live-workflow-duration-seconds"))


@pytest.fixture
def live_workflow_interval_seconds(pytestconfig: pytest.Config) -> float:
    return float(pytestconfig.getoption("--live-workflow-interval-seconds"))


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
def sample_coinbase_payload() -> dict[str, Any]:
    return {
        "data": {
            "base": "BTC",
            "currency": "USD",
            "amount": "50000.12",
        }
    }


@pytest.fixture
def sample_btc_record() -> BTCPriceRecord:
    return BTCPriceRecord(
        timestamp=datetime(2026, 4, 22, 10, 0, 0, tzinfo=timezone.utc),
        price_usd=50000.12,
    )


@pytest.fixture
def email_configuration_present() -> bool:
    return all(
        os.getenv(name)
        for name in ("EMAIL_SENDER", "EMAIL_PASSWORD", "EMAIL_RECEIVER", "SMTP_SERVER", "SMTP_PORT")
    )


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
    global _PYTEST_BTC_SUMMARY_HTML

    _ensure_test_run_dir()
    resolved_html_path = _get_html_report_path(session.config)
    if resolved_html_path is not None:
        session.config.option.htmlpath = str(resolved_html_path)
    session.config._pytest_started_at = datetime.now().astimezone()
    _PYTEST_BTC_SUMMARY_HTML = ""
    shutil.rmtree(_get_report_artifacts_dir(), ignore_errors=True)
    if _should_start_pytest_session_collector(session.config):
        collector = PytestBTCSessionCollector(
            output_dir=_get_results_email_dir(),
            interval_seconds=_get_pytest_btc_collection_interval_seconds(),
        )
        session.config._pytest_btc_collector = collector
        collector.start()


def pytest_sessionfinish(session: pytest.Session, exitstatus: int) -> None:
    global _PYTEST_BTC_SUMMARY_HTML
    session.config._btc_exitstatus = exitstatus

    with _suppress_app_console_logs():
        collector = getattr(session.config, "_pytest_btc_collector", None)
        if collector is not None:
            collector.stop()
            session.config._pytest_btc_artifacts = collector.build_artifacts()
        else:
            # When live collection is disabled/unavailable, still try to generate a graph
            # from an offline dataset (see PytestBTCSessionCollector.build_artifacts).
            session.config._pytest_btc_artifacts = PytestBTCSessionCollector(
                output_dir=_get_results_email_dir(),
                interval_seconds=_get_pytest_btc_collection_interval_seconds(),
            ).build_artifacts()

        summary = _build_test_results_summary(session.config, exitstatus)
        btc_artifacts = getattr(session.config, "_pytest_btc_artifacts", {}) or {}
        max_price_display = _format_max_btc_price(btc_artifacts.get("max_price"))
        samples_display = str(btc_artifacts.get("records_collected", 0))
        peak_time = str(btc_artifacts.get("max_price_timestamp") or "Not available")
        graph_path = btc_artifacts.get("graph_path")
        graph_html = "<p class='btc-run-card__note'>No graph was generated for this pytest run.</p>"
        if graph_path and Path(graph_path).exists():
            import base64

            encoded_graph = base64.b64encode(Path(graph_path).read_bytes()).decode("ascii")
            graph_html = (
                "<div class='btc-run-card__graph'>"
                "<div class='btc-run-card__graph-label'>Bitcoin Price Graph</div>"
                f"<img src='data:image/png;base64,{encoded_graph}' alt='Bitcoin price graph for pytest session'>"
                "</div>"
            )

        warning_html = ""
        if btc_artifacts.get("error"):
            warning_html = (
                f"<p class='btc-run-card__note'>Collection warning: "
                f"{escape(str(btc_artifacts['error']))}</p>"
            )

        _PYTEST_BTC_SUMMARY_HTML = (
            "<section class='btc-run-card'>"
            "<div class='btc-run-card__content'>"
            "<div class='btc-run-card__stats'>"
            "<div class='btc-run-card__eyebrow'>Pytest BTC Session Window</div>"
            "<h2>Bitcoin prices captured while tests were running</h2>"
            f"<p class='btc-run-card__copy'>Run window: {escape(summary['started_at'])} to {escape(summary['finished_at'])}.</p>"
            "<div class='btc-run-card__stat-grid'>"
            f"<div class='btc-run-card__stat'><span>Max BTC price</span><strong>{escape(max_price_display)}</strong></div>"
            f"<div class='btc-run-card__stat'><span>Samples collected</span><strong>{escape(samples_display)}</strong></div>"
            f"<div class='btc-run-card__stat'><span>Peak recorded at</span><strong>{escape(peak_time)}</strong></div>"
            f"<div class='btc-run-card__stat'><span>Duration</span><strong>{escape(str(summary['duration_seconds']))} seconds</strong></div>"
            "</div>"
            f"{warning_html}"
            "</div>"
            f"{graph_html}"
            "</div>"
            "</section>"
        )

        summary_path = _write_test_results_summary_artifact(session.config, summary)
        html_report_path = _get_html_report_path(session.config)
        email_result = {
            "status": "disabled",
            "message": "Results email disabled for this run.",
        }
        if _should_send_results_email_for_run(session.config):
            email_result = _send_results_email(
                session.config,
                exitstatus,
                summary,
                summary_path,
            )

        session.config._btc_terminal_summary = {
            "summary": summary,
            "summary_path": str(summary_path.resolve()),
            "html_report_path": str(html_report_path.resolve()) if html_report_path else "Not available",
            "email_result": email_result,
            "btc_artifacts": btc_artifacts,
        }


def pytest_collection_modifyitems(config: pytest.Config, items: list[pytest.Item]) -> None:
    collected_types: set[str] = set()
    contains_smoke_tests = False
    manual_requested = _manual_tests_are_explicitly_requested(config)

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
        elif "live" in path_parts:
            item.add_marker(pytest.mark.live)
        elif "stress" in path_parts:
            item.add_marker(pytest.mark.stress)

        lowered_nodeid = item.nodeid.lower()
        if "smoke" in lowered_nodeid:
            item.add_marker(pytest.mark.smoke)
        if item.get_closest_marker("live_api"):
            item.add_marker(pytest.mark.live)
        if "email" in lowered_nodeid:
            item.add_marker(pytest.mark.email)
        if "e2e_manual" in lowered_nodeid:
            item.add_marker(pytest.mark.manual)

        inferred_type = _infer_test_type(item)
        if inferred_type != "unclassified":
            collected_types.add(inferred_type)
        if item.get_closest_marker("smoke") or "smoke" in lowered_nodeid:
            contains_smoke_tests = True

        if item.get_closest_marker("stress") and not config.getoption("--run-stress"):
            item.add_marker(pytest.mark.skip(reason="stress tests require --run-stress"))
        if item.get_closest_marker("manual") and not manual_requested:
            item.add_marker(
                pytest.mark.skip(
                    reason="manual tests run only when explicitly selected with -m manual, a manual test path, or --run-manual"
                )
            )

    config._collected_test_types = collected_types
    config._contains_smoke_tests = contains_smoke_tests

    items.sort(
        key=lambda item: (
            TYPE_ORDER.get(_infer_test_type(item), TYPE_ORDER["unclassified"]),
            str(item.path),
            item.location[1],
            item.name,
        )
    )


def _write_final_terminal_summary(terminalreporter, exitstatus: int, config: pytest.Config) -> None:
    payload = getattr(config, "_btc_terminal_summary", None)
    if not payload:
        return

    summary = payload["summary"]
    email_result = payload["email_result"]
    btc_artifacts = payload.get("btc_artifacts", {}) or {}
    status = "PASSED" if exitstatus == 0 else "FAILED"
    duration_display = _format_duration_for_email(float(summary["duration_seconds"]))
    result_counts = (
        f"passed={summary['passed']} | failed={summary['failed']} | "
        f"errors={summary['errors']} | skipped={summary['skipped']} | "
        f"deselected={summary['deselected']}"
    )

    terminalreporter.ensure_newline()
    terminalreporter.write_sep("=", "BITCOIN AUTOMATION TEST RUN SUMMARY", green=exitstatus == 0, red=exitstatus != 0)
    terminalreporter.write_line(f"Status: {status}", green=exitstatus == 0, red=exitstatus != 0)
    terminalreporter.write_line(f"Results: {result_counts}")
    terminalreporter.write_line(f"Duration: {duration_display}")
    terminalreporter.write_line(f"HTML report: {payload['html_report_path']}", green=True)
    terminalreporter.write_line(f"Summary JSON: {payload['summary_path']}")

    graph_path = btc_artifacts.get("graph_path")
    if graph_path:
        terminalreporter.write_line(f"BTC graph: {Path(graph_path).resolve()}")

    email_message = email_result.get("message", "Results email status unavailable.")
    email_status = email_result.get("status")
    terminalreporter.write_line(
        email_message,
        green=email_status == "sent",
        yellow=email_status in {"not_sent", "disabled"},
        red=email_status == "failed",
    )
    terminalreporter.write_sep("=", "END OF TEST RUN", green=exitstatus == 0, red=exitstatus != 0)


def pytest_unconfigure(config: pytest.Config) -> None:
    run_dir = _get_test_run_dir()
    html_path = getattr(config.option, "htmlpath", None)
    if run_dir and html_path:
        source_path = Path(html_path)
        target_path = run_dir / source_path.name
        if (
            not source_path.is_absolute()
            and source_path == Path("report.html")
            and source_path.exists()
            and source_path.resolve() != target_path.resolve()
        ):
            target_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(source_path), str(target_path))

    terminal_reporter = config.pluginmanager.getplugin("terminalreporter")
    if terminal_reporter is None:
        return

    exitstatus = int(getattr(config, "_btc_exitstatus", 1))
    _write_final_terminal_summary(terminal_reporter, exitstatus, config)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_protocol(item: pytest.Item, nextitem: pytest.Item | None):
    global _CURRENT_TERMINAL_SECTION

    terminal_reporter = item.config.pluginmanager.getplugin("terminalreporter")
    test_type = _infer_test_type(item)
    if terminal_reporter and _CURRENT_TERMINAL_SECTION != test_type:
        terminal_reporter.ensure_newline()
        terminal_reporter.write_sep("=", f"{test_type.upper()} TESTS")
        _CURRENT_TERMINAL_SECTION = test_type

    yield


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
    display_name = getattr(report, "display_name", report.nodeid)
    cells[:] = [
        cells[0],
        (
            "<td>"
            f"<div class='test-name'>{escape(display_name)}</div>"
            f"<div class='test-nodeid'>{escape(report.nodeid)}</div>"
            "</td>"
        ),
        f"<td><span class='type-pill type-pill--{escape(test_type)}'>{escape(test_type)}</span></td>",
        f"<td class='report-cell'>{escape(action)}</td>",
        f"<td class='report-cell'>{escape(expected_result)}</td>",
        f"<td class='report-cell'>{escape(actual_result)}</td>",
        cells[-1],
    ]


def pytest_html_report_title(report) -> None:
    report.title = "Bitcoin Automation Test Report"


def pytest_html_results_summary(prefix: list[Any], summary: list[Any], postfix: list[Any]) -> None:
    prefix.extend(
        [
            """
            <style>
              :root {
                --bg: #1d2127;
                --panel: #262c34;
                --panel-2: #2d343d;
                --panel-3: #1a1f25;
                --text: #edf2f7;
                --muted: #a6b0bd;
                --line: #3a424d;
                --accent: #7dd3fc;
                --accent-2: #f59e0b;
                --pass: #34d399;
                --fail: #f87171;
                --skip: #fbbf24;
              }
              body {
                background:
                  radial-gradient(circle at top, #39414c 0%, var(--bg) 40%, #171b20 100%);
                color: var(--text);
                font-family: "Segoe UI", Tahoma, Geneva, Verdana, sans-serif;
                padding: 20px;
              }
              h1, h2, p, a, .log { color: var(--text) !important; }
              a { color: var(--accent) !important; }
              #title {
                font-size: 32px;
                margin-bottom: 8px;
              }
              .btc-run-card {
                margin: 16px 0 28px;
                padding: 24px;
                border-radius: 22px;
                background: linear-gradient(135deg, rgba(17,24,39,0.96), rgba(29,36,48,0.96));
                border: 1px solid var(--line);
                box-shadow: 0 20px 50px rgba(0, 0, 0, 0.28);
              }
              .btc-run-card__content {
                display: flex;
                gap: 20px;
                align-items: stretch;
                flex-wrap: wrap;
              }
              .btc-run-card__stats {
                flex: 1 1 240px;
                min-width: 240px;
              }
              .btc-run-card__eyebrow,
              .btc-run-card__graph-label {
                font-size: 12px;
                letter-spacing: 0.08em;
                text-transform: uppercase;
                color: var(--accent);
                margin-bottom: 10px;
                font-weight: 700;
              }
              .btc-run-card h2 {
                margin: 0 0 10px;
                font-size: 28px;
              }
              .btc-run-card__copy,
              .btc-run-card__note {
                color: var(--muted);
                line-height: 1.7;
              }
              .btc-run-card__stat-grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
                gap: 14px;
                margin-top: 18px;
              }
              .btc-run-card__stat {
                padding: 16px;
                border-radius: 18px;
                border: 1px solid var(--line);
                background: rgba(38, 44, 52, 0.7);
              }
              .btc-run-card__stat span {
                display: block;
                color: var(--muted);
                font-size: 13px;
                margin-bottom: 8px;
                text-transform: uppercase;
                letter-spacing: 0.04em;
              }
              .btc-run-card__stat strong {
                font-size: 24px;
                color: #ffffff;
              }
              .btc-run-card__graph {
                flex: 2 1 420px;
                min-width: 320px;
                padding: 18px;
                border-radius: 20px;
                border: 1px solid var(--line);
                background: rgba(17, 24, 39, 0.82);
              }
              .btc-run-card__graph img {
                display: block;
                width: 100%;
                border-radius: 16px;
                border: 1px solid var(--line);
              }
              /* pytest-html includes a media viewer template with empty src attributes.
                 Hide these placeholders so they don't render as broken images/videos. */
              .media-container__viewport img[src=""] {
                display: none !important;
              }
              .media-container__viewport video source[src=""] {
                display: none !important;
              }
              #environment, #results-table {
                width: 100%;
                border-collapse: separate;
                border-spacing: 0;
                background: rgba(38, 44, 52, 0.94);
                border: 1px solid var(--line);
                border-radius: 18px;
                overflow: hidden;
                box-shadow: 0 20px 50px rgba(0, 0, 0, 0.28);
              }
              #environment td, #results-table th, #results-table td {
                border: 1px solid var(--line);
                padding: 14px 16px;
                vertical-align: top;
              }
              #environment tr:nth-child(odd) {
                background: rgba(255, 255, 255, 0.02);
              }
              #results-table th {
                background: var(--panel-3);
                color: #ffffff;
                text-transform: uppercase;
                letter-spacing: 0.08em;
                font-size: 11px;
              }
              #results-table td {
                background: rgba(38, 44, 52, 0.9);
              }
              .passed .col-result, span.passed { color: var(--pass) !important; font-weight: 700; }
              .failed .col-result, .error .col-result, span.failed, span.error { color: var(--fail) !important; font-weight: 700; }
              .skipped .col-result, .xfailed .col-result, .rerun .col-result, span.skipped, span.xfailed, span.rerun { color: var(--skip) !important; font-weight: 700; }
              .test-name {
                font-size: 15px;
                font-weight: 700;
                color: #ffffff;
                margin-bottom: 6px;
              }
              .test-nodeid {
                color: var(--muted);
                font-size: 12px;
                line-height: 1.5;
                word-break: break-word;
              }
              .type-pill {
                display: inline-flex;
                align-items: center;
                padding: 6px 10px;
                border-radius: 999px;
                background: #192028;
                border: 1px solid #394452;
                color: #dbeafe;
                font-size: 11px;
                text-transform: uppercase;
                letter-spacing: 0.08em;
                font-weight: 700;
              }
              .report-cell {
                line-height: 1.6;
                min-width: 220px;
                color: var(--text);
              }
              .detail-card {
                margin: 0 0 16px;
                padding: 16px 18px;
                border-radius: 16px;
                background: var(--panel-3);
                border: 1px solid var(--line);
              }
              .detail-card__label {
                color: var(--accent-2);
                text-transform: uppercase;
                letter-spacing: 0.08em;
                font-size: 11px;
                font-weight: 700;
                margin-bottom: 8px;
              }
              .detail-card__value {
                margin: 0;
                white-space: pre-wrap;
                color: var(--text);
                font-family: Consolas, "Courier New", monospace;
              }
              .logwrapper, .logwrapper .logexpander {
                background: var(--panel-3) !important;
                border-color: var(--line) !important;
              }
              .logwrapper .log {
                background: var(--panel-3);
                border-color: var(--line);
              }
              .col-links__extra {
                display: inline-block;
                margin: 0 8px 8px 0;
                padding: 8px 12px;
                border-radius: 999px;
                background: #1b2430;
                border: 1px solid #314053;
                text-decoration: none;
              }
            </style>
            """,
            """
            <section style="margin: 0 0 24px; padding: 28px 30px; border-radius: 22px; background: linear-gradient(135deg, rgba(46, 53, 62, 0.97), rgba(31, 36, 43, 0.97)); border: 1px solid #3a424d; box-shadow: 0 20px 50px rgba(0,0,0,0.30);">
              <div style="display:inline-block; padding:6px 12px; border-radius:999px; background:#12171d; color:#7dd3fc; font-size:12px; font-weight:700; letter-spacing:0.08em; text-transform:uppercase;">QA Evidence</div>
              <h2 style="margin:14px 0 8px; font-size:28px;">Bitcoin Automation Test Report</h2>
              <p style="margin:0; color:#a6b0bd; font-size:15px; line-height:1.7;">Dark-mode execution report with clearer test names, explicit expected and actual results, and quick links to issue bundles for assignment-friendly evidence.</p>
            </section>
            """,
            _PYTEST_BTC_SUMMARY_HTML,
        ]
    )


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
        report.display_name = _get_display_name(item)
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
