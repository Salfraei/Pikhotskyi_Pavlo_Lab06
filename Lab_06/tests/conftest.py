"""Спільні pytest fixtures: setup, scope, teardown і тестова ізоляція."""
from __future__ import annotations
from datetime import date
from pathlib import Path
import csv
import pytest
from student_manager.lab06.models import Researcher, Experiment, Measurement, ExperimentResult, ExperimentSeries
from student_manager.lab06.storage import FIELDS

@pytest.fixture
def researcher() -> Researcher:
    return Researcher("Olena Ivanenko")

@pytest.fixture
def result_factory(researcher):
    def create(identifier: int = 1, value: float = 20.0, *, parameter: str = "temperature",
               unit: str = "C", name: str = "Heat", researcher_name: str | None = None):
        researcher_ = researcher if researcher_name is None else Researcher(researcher_name)
        return ExperimentResult(Experiment(identifier, name, researcher_),
                                Measurement(parameter, value, unit, date(2026, 11, 20)))
    return create

@pytest.fixture
def series(result_factory) -> ExperimentSeries:
    return ExperimentSeries([result_factory(1, 10.0), result_factory(2, 20.0), result_factory(3, 30.0)])

@pytest.fixture(scope="module")
def parameter_rules() -> tuple[frozenset[str], frozenset[str]]:
    return frozenset({"temperature", "voltage", "pressure"}), frozenset({"C", "V", "kPa"})

@pytest.fixture
def temporary_csv(tmp_path: Path):
    """Приклад fixture із yield та explicit teardown."""
    created: list[Path] = []
    def write(rows: list[dict[str, object]], name: str = "measurements.csv") -> Path:
        path = tmp_path / name
        with path.open("w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(rows)
        created.append(path)
        return path
    yield write
    for path in created:
        path.unlink(missing_ok=True)

@pytest.fixture
def valid_row() -> dict[str, str]:
    return {"experiment_id": "1", "name": "Heat", "researcher": "Olena",
            "parameter": "temperature", "value": "22.5", "unit": "C", "date": "2026-11-20"}
