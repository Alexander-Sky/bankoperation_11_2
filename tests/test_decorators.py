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
    result = test_function_with_file()
    assert result == "success"
    assert os.path.exists("test.log")
    os.remove("test.log")


def test_log_decorator_caplog(caplog):
    caplog.set_level(logging.INFO)
    test_function()
    assert "Вызов функции test_function" in caplog.text
    assert "test_function ok" in caplog.text


def test_log_decorator_error():
    @log()
    def failing_function():
        raise ValueError("Test error")

    with pytest.raises(ValueError):
        failing_function()
