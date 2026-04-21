import shutil
import uuid
from pathlib import Path

import pytest

from utils.file_handler import FileHandler
from utils.graph_generator import GraphGenerator


@pytest.fixture
def temp_dir() -> Path:
    path = Path("tests") / "_tmp" / str(uuid.uuid4())
    path.mkdir(parents=True, exist_ok=True)
    yield path
    shutil.rmtree(path, ignore_errors=True)


def test_generate_graph_raises_when_input_file_missing(temp_dir):
    json_path = temp_dir / "missing_file.json"
    graph_path = temp_dir / "bitcoin_graph.png"

    generator = GraphGenerator(
        input_file=str(json_path),
        output_file=str(graph_path)
    )

    with pytest.raises(FileNotFoundError):
        generator.generate_graph()


def test_generate_graph_raises_when_no_records_exist(temp_dir):
    json_path = temp_dir / "bitcoin_prices.json"
    graph_path = temp_dir / "bitcoin_graph.png"

    handler = FileHandler(output_file=str(json_path))
    handler.save_records([])

    generator = GraphGenerator(
        input_file=str(json_path),
        output_file=str(graph_path)
    )

    with pytest.raises(ValueError):
        generator.generate_graph()


def test_generate_graph_creates_output_file(temp_dir):
    json_path = temp_dir / "bitcoin_prices.json"
    graph_path = temp_dir / "bitcoin_graph.png"

    handler = FileHandler(output_file=str(json_path))
    handler.save_records([
        {"timestamp": "2026-04-19T10:00:00+03:00", "price_usd": 50000.0},
        {"timestamp": "2026-04-19T10:01:00+03:00", "price_usd": 51000.0},
        {"timestamp": "2026-04-19T10:02:00+03:00", "price_usd": 52000.0},
    ])

    generator = GraphGenerator(
        input_file=str(json_path),
        output_file=str(graph_path)
    )

    result = generator.generate_graph()

    assert graph_path.exists()
    assert result == str(graph_path)
