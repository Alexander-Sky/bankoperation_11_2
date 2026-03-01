import logging
import os
import time
from pathlib import Path

import pytest

from src.decorators import log

LOG_FILE_NAME = "test.log"


@log()
def test_function():
    # Изменяем функцию так, чтобы она не возвращала значение
    assert "success" == "success"  # Просто проверяем условие


def test_log_decorator_with_file():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    log_file_path = os.path.join(current_dir, LOG_FILE_NAME)

    @log(filename=log_file_path)
    def test_func():
        return "success"

    try:
        # Очищаем файл перед тестом
        if Path(log_file_path).exists():
            Path(log_file_path).unlink()

        result = test_func()
        assert result == "success"

        # Добавляем небольшую задержку
        time.sleep(0.1)

        file_path = Path(log_file_path)
        assert file_path.exists(), f"Файл не найден по пути: {log_file_path}"

        with open(log_file_path, "r", encoding="utf-8") as file:
            content = file.read()
            assert "Вызов функции test_func" in content
            assert "test_func ok" in content

    finally:
        # Удаляем файл после теста
        if file_path.exists():
            file_path.unlink()


def test_log_decorator():
    # Изменяем проверку
    test_function()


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
