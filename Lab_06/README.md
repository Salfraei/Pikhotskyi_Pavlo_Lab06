# Лабораторна робота №6 — Автоматизоване тестування Python-програм

## Description

**Дисципліна:** «Професійний Python». **Студент:** Піхоцький Павло; **група:** ФеП-31.  
Індивідуальний variant: **15** — «Система обліку результатів наукових експериментів».

Мета лабораторної — створити відтворюваний `pytest`-набір unit та integration tests для наскрізного Python-проєкту. Предметні сутності: `Experiment`, `Measurement`, `Researcher`, `ExperimentResult`, `ExperimentSeries`. Перевіряються правильні й помилкові дані, крайові значення, серіалізація, конфігурація, моки залежностей та взаємодії компонентів.

**Відповідність методичці:** `pytest.raises`, `pytest.approx`, `@pytest.mark.parametrize`, fixtures та fixture `yield`, `tmp_path`, `monkeypatch`, `Mock`, `MagicMock`, `AsyncMock`, `return_value`, `side_effect`, `assert_called_once_with`, unit/integration tests, statement/branch coverage та HTML-звіт. Звіт міститься лише в `Lab_06/report/Pikhotskyi_Pavlo_Lab06_V15.pdf`.

Проєкт зберігає модулі ЛР №1–5 у `src/student_manager/`, щоб перевіряти регресії після додавання тестованих компонентів ЛР №6.

## Requirements

Windows 10/11, VS Code, Python **3.12** (задекларовано `>=3.11`). Залежності для програмного коду: `PyYAML`. Dev-залежності: `pytest`, `pytest-cov`, `pytest-asyncio`, `mypy` (для сумісної ЛР №4).

## Installation

У PowerShell терміналі VS Code слід перейти **саме в `Lab_06`**, де знаходиться `pyproject.toml`:

```powershell
cd "D:\Labs\prof PY\Pikhotskyi_Pavlo_Lab06\Lab_06"
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
```

`pip install -e` із кореня `Pikhotskyi_Pavlo_Lab06` не спрацює, оскільки `pyproject.toml` лежить всередині `Lab_06`.

## Run

Демонстрація ЛР №6 з налаштуваннями YAML (після активації .venv: `python -m student_manager.lab06.main`):

```powershell
.\.venv\Scripts\python.exe -m student_manager.lab06.main --config config_lab06.yaml
```

Усі тести, включно з попередніми лабораторними:

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

Поточна ЛР №6, тільки unit tests та integration tests:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/unit tests/integration -v
```

Один конкретний тест:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/integration/test_pipeline.py::test_full_tolerant_pipeline -v
```

Statement і branch coverage для **нових модулів ЛР №6** із HTML-репортом:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --cov=student_manager.lab06 --cov-branch --cov-report=term-missing --cov-report=html:results/htmlcov --cov-report=json:results/coverage.json
```

`results/htmlcov/index.html` відкривається через браузер; `results/coverage.json` містить машинозчитувані метрики. У coverage вимірюється саме `student_manager.lab06`, а не необов'язково задіяні модулі попередніх лабораторних.

Для демонстрації попередньої ЛР №5 доступна точка запуску:

```powershell
python -m student_manager.lab05.main --mode demo
```

## Project structure

```text
Lab_06/
├── .gitignore, .gitattributes, README.md, pyproject.toml
├── config.yaml, config_lab06.yaml
├── src/student_manager/
│   ├── models.py, services.py, main.py, readers.py, repositories.py
│   ├── lab02/, lab03/, lab04/, lab05/
│   └── lab06/
│       ├── models.py, services.py, storage.py, config.py
│       ├── classifier.py, async_source.py, exceptions.py, main.py
│       └── __init__.py
├── tests/
│   ├── conftest.py
│   ├── unit/test_models.py, test_services.py, test_storage.py
│   ├── unit/test_config.py, test_classification.py
│   ├── integration/test_pipeline.py
│   └── test_*.py (регресійні тести попередніх ЛР)
├── data/experiments_lab06.csv
├── docs/test_matrix.csv, testing_notes.md, coverage_overview.png
├── results/pytest_full.txt, pytest_coverage.txt, coverage.json, htmlcov/
├── output/experiments_lab06.json
└── report/Pikhotskyi_Pavlo_Lab06_V15.pdf
```

## Test matrix

| Компонент | Успішний сценарій | Межа/помилка | Інструмент |
|---|---|---|---|
| Моделі | Experiment/Measurement/Series | ID 0, NaN/Inf, порожня Series | fixtures, parametrize, raises, approx |
| CSV | читання, валідація, фільтрація | пошкоджені числові дані/заголовок | tmp_path, raises, integration |
| JSON | експорт коректних даних | збій запису, атомарність | tmp_path, Mock, side_effect |
| YAML | дозволені параметри й одиниці | відсутнє поле, неправильний прапорець | monkeypatch, raises |
| Repository / Service | додавання та підсумки | дублікати, падіння залежності | fake, Mock, return_value, side_effect |
| Async source | отримання вимірювання | помилка джерела, неправильний тип | AsyncMock, pytest-asyncio |
| Наскрізний процес | CSV → об'єкти → статистика → JSON | tolerant/strict, помилка конфігурації | integration + real tmp files |

## Author

Піхоцький Павло · група ФеП-31 · варіант №15 · 2026 рік.  
Викладач: Свелеба Сергій Андрійович.
