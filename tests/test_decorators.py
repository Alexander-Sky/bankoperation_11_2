import logging
import os
import tempfile

import pytest

from src.decorators import log


# Создаем тестовые функции
@log()
def test_function():
    return "success"


@log(filename="test.log")
def test_function_with_file():
    return "success"


def test_log_decorator():
    result = test_function()
    assert result == "success"


def test_log_decorator_with_file():
    # Создаем временный файл
    with tempfile.NamedTemporaryFile(delete=False, mode="w") as temp:
        temp_filename = temp.name

    @log(filename=temp_filename)
    def test_func():
        return "success"

    result = test_func()
    assert result == "success"
    assert os.path.exists(temp_filename)

    # Удаляем файл после теста
    try:
        os.remove(temp_filename)
    except OSError:
        pass


def test_log_decorator_capsys(capsys):
    # Очищаем существующую конфигурацию логирования
    logging.getLogger().handlers = []

    # Настраиваем логирование в консоль
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(message)s",
        handlers=[logging.StreamHandler()],
    )

    test_function()
    captured = capsys.readouterr()
    assert "Вызов функции test_function" in captured.out
    assert "test_function ok" in captured.out


def test_log_decorator_error():
    @log()
    def failing_function():
        raise ValueError("Test error")

    with pytest.raises(ValueError):
        failing_function()
