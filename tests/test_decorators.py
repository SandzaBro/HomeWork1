from pathlib import Path

import pytest
from _pytest.capture import CaptureFixture

from src.decorators import log


def test_log_to_console_ok(capsys: CaptureFixture[str]) -> None:
    """Тест на успешное выполнение декоратора логирования и записи результата в консоль"""

    @log()
    def add(x: int, y: int) -> int:
        return x + y

    result: int = add(1, 2)

    captured = capsys.readouterr()
    assert result == 3
    assert captured.out.strip() == "add ok"


def test_log_to_console_error(capsys: CaptureFixture[str]) -> None:
    """Тест на ошибку выполнение декоратора логирования"""

    @log()
    def divide(x: float, y: float) -> float:
        return x / y

    with pytest.raises(ZeroDivisionError):
        divide(10, 0)

    captured = capsys.readouterr()
    expected: str = "divide error: ZeroDivisionError. Inputs: (10, 0), {}"
    assert captured.out.strip() == expected


def test_log_to_file_ok(tmp_path: Path) -> None:
    """Тест на успешное выполнение декоратора логирования и записи результата в файл"""
    log_file: Path = tmp_path / "mylog.txt"

    @log(filename=str(log_file))
    def addition_function(x: int, y: int) -> int:
        return x + y

    result: int = addition_function(1, 2)

    assert result == 3
    assert log_file.exists()
    content: str = log_file.read_text(encoding="utf-8").strip()
    assert content == "addition_function ok"


def test_log_to_file_error(tmp_path: Path) -> None:
    """Тест на ошибку выполнение декоратора логирования"""
    log_file: Path = tmp_path / "mylog.txt"

    @log(filename=str(log_file))
    def division_function(x: float, y: float) -> float:
        return x / y

    with pytest.raises(ZeroDivisionError):
        division_function(1, 0)

    assert log_file.exists()
    content: str = log_file.read_text(encoding="utf-8").strip()
    expected: str = "division_function error: ZeroDivisionError. Inputs: (1, 0), {}"
    assert content == expected
