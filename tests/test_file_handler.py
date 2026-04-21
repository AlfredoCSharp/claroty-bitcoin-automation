import shutil
import uuid
from pathlib import Path

import pytest

from utils.file_handler import FileHandler


@pytest.fixture
def temp_dir() -> Path:
    path = Path("tests") / "_tmp" / str(uuid.uuid4())
    path.mkdir(parents=True, exist_ok=True)
    yield path
    shutil.rmtree(path, ignore_errors=True)


def test_load_records_returns_empty_list_when_file_does_not_exist(temp_dir):
    file_path = temp_dir / "test_btc_prices.json"
    handler = FileHandler(output_file=str(file_path))

    records = handler.load_records()

    assert records == []


def test_save_and_load_records(temp_dir):
    file_path = temp_dir / "test_btc_prices.json"
    handler = FileHandler(output_file=str(file_path))

    records = [
        {"timestamp": "2026-04-19T10:00:00+03:00", "price_usd": 50000.0},
        {"timestamp": "2026-04-19T10:01:00+03:00", "price_usd": 51000.0},
    ]

    handler.save_records(records)
    loaded_records = handler.load_records()

    assert loaded_records == records


def test_get_max_price_returns_zero_when_no_records(temp_dir):
    file_path = temp_dir / "test_btc_prices.json"
    handler = FileHandler(output_file=str(file_path))

    assert handler.get_max_price() == 0.0


def test_get_max_price_returns_highest_value(temp_dir):
    file_path = temp_dir / "test_btc_prices.json"
    handler = FileHandler(output_file=str(file_path))

    records = [
        {"timestamp": "2026-04-19T10:00:00+03:00", "price_usd": 50000.0},
        {"timestamp": "2026-04-19T10:01:00+03:00", "price_usd": 54000.0},
        {"timestamp": "2026-04-19T10:02:00+03:00", "price_usd": 53000.0},
    ]

    handler.save_records(records)

    assert handler.get_max_price() == 54000.0
