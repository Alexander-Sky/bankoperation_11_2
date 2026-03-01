from src.decorators import log
import pytest
import tempfile
import os
from pathlib import Path
import logging
import time  # Добавим задержку для уверенности


@log()
def test_function():
    return "success"


def test_log_decorator_with_file():
    temp_dir = tempfile.gettempdir()
    temp_filename = os.path.join(temp_dir, "test.log")

    @log(filename=temp_filename)
    def test_func():
        return "success"

    result = test_func()
    assert result == "success"

    # Добавляем небольшую задержку
    time.sleep(0.1)

    file_path = Path(temp_filename)
    assert file_path.exists(), f"Файл не найден по пути: {temp_filename}"

    with open(temp_filename, 'r') as file:
        content = file.read()
        assert "Вызов функции test_func" in content
        assert "test_func ok" in content

    file_path.unlink()


def test_log_decorator():
    result = test_function()
    assert result == "success"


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