from __future__ import annotations

import argparse
import importlib.util
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
TEST_RUNS_DIR = PROJECT_ROOT / "test_runs"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run pytest with managed artifact folders.")
    parser.add_argument(
        "--layer",
        choices=("all", "unit", "integration", "e2e", "stress"),
        default="all",
        help="Select which test layer to run.",
    )
    parser.add_argument("--file", help="Run a specific test file from the project root.")
    parser.add_argument("--function", help="Run a specific test function within the selected file.")
    parser.add_argument("--keyword", help="Run tests matching a pytest -k expression.")
    parser.add_argument(
        "--live-assignment-test",
        action="store_true",
        help="Run the configurable live Coinbase collection workflow test that persists samples, generates a graph, and validates the rich email report.",
    )
    parser.add_argument("--coverage", action="store_true", help="Generate terminal and HTML coverage reports.")
    parser.add_argument(
        "--use-mock-data",
        action="store_true",
        help="Legacy compatibility flag. Mock-data tests now run by default.",
    )
    parser.add_argument(
        "--mock-data-only",
        action="store_true",
        help="Run only tests marked with mock_data.",
    )
    parser.add_argument("--no-html", action="store_true", help="Disable pytest-html report generation.")
    parser.add_argument("--no-artifacts", action="store_true", help="Disable timestamped run directory creation.")
    parser.add_argument("--test-iterations", type=int, default=5, help="Iteration count for configurable tests.")
    parser.add_argument("--test-duration-seconds", type=float, default=0.0, help="Optional duration budget for configurable tests.")
    parser.add_argument("--test-sleep-interval", type=float, default=0.0, help="Optional sleep interval for configurable tests.")
    parser.add_argument("--live-workflow-duration-seconds", type=float, default=3600.0, help="Duration for the live assignment workflow test in seconds.")
    parser.add_argument("--live-workflow-interval-seconds", type=float, default=60.0, help="Collection interval for the live assignment workflow test in seconds.")
    parser.add_argument("pytest_args", nargs="*", help="Additional raw pytest arguments.")
    return parser


def create_run_dir() -> Path:
    TEST_RUNS_DIR.mkdir(parents=True, exist_ok=True)
    run_dir = TEST_RUNS_DIR / datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "generated").mkdir(exist_ok=True)
    (run_dir / "logs").mkdir(exist_ok=True)
    return run_dir


def build_pytest_command(args: argparse.Namespace, run_dir: Path | None) -> list[str]:
    command = [sys.executable, "-m", "pytest"]

    if args.layer == "stress":
        command.extend(["--run-stress", "-m", "stress"])
    elif args.layer in {"unit", "integration", "e2e"}:
        command.extend(["-m", args.layer])
    else:
        command.extend(["-m", "not stress"])

    if not args.no_html and run_dir is not None:
        command.extend([
            f"--html={run_dir / 'report.html'}",
            "--self-contained-html",
        ])

    if run_dir is not None:
        command.extend(["-o", f"log_file={run_dir / 'logs' / 'test.log'}"])

    if args.coverage:
        command.extend(["--cov=.", "--cov-report=term-missing"])
        if run_dir is not None:
            command.append(f"--cov-report=html:{run_dir / 'coverage'}")

    if args.file:
        node = args.file
        if args.function:
            node = f"{node}::{args.function}"
        command.append(node)
    elif args.function:
        raise SystemExit("--function requires --file")
    elif args.live_assignment_test:
        command.append(
            "tests/e2e/test_main_workflow.py::test_live_assignment_workflow_collects_coinbase_prices_generates_graph_and_rich_email"
        )

    if args.keyword:
        command.extend(["-k", args.keyword])

    if args.mock_data_only:
        command.extend(["-m", "mock_data"])

    if args.live_assignment_test:
        command.extend([
            "--live-workflow-duration-seconds", str(args.live_workflow_duration_seconds),
            "--live-workflow-interval-seconds", str(args.live_workflow_interval_seconds),
        ])

    command.extend(args.pytest_args)
    return command


def ensure_optional_dependencies(args: argparse.Namespace) -> None:
    if args.coverage and importlib.util.find_spec("pytest_cov") is None:
        raise SystemExit(
            "Coverage support requires pytest-cov. Install dependencies with "
            "`pip install -r requirements.txt` before using --coverage."
        )

    if not args.no_html and importlib.util.find_spec("pytest_html") is None:
        raise SystemExit(
            "HTML reporting requires pytest-html. Install dependencies with "
            "`pip install -r requirements.txt` before generating report.html."
        )


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    ensure_optional_dependencies(args)

    run_dir = None if args.no_artifacts else create_run_dir()
    env = os.environ.copy()
    if run_dir is not None:
        env["TEST_RUN_DIR"] = str(run_dir)
    env["TEST_ITERATIONS"] = str(args.test_iterations)
    env["TEST_DURATION_SECONDS"] = str(args.test_duration_seconds)
    env["TEST_SLEEP_INTERVAL"] = str(args.test_sleep_interval)
    env["INCLUDE_MOCK_DATA"] = "1" if args.use_mock_data else env.get("INCLUDE_MOCK_DATA", "")

    command = build_pytest_command(args, run_dir)
    print("Running:", " ".join(command))
    if run_dir is not None:
        print("Artifacts:", run_dir)

    completed = subprocess.run(command, cwd=PROJECT_ROOT, env=env)
    return completed.returncode


if __name__ == "__main__":
    raise SystemExit(main())
