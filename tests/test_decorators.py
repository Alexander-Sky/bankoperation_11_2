from src.decorators import log
import pytest
import os
import logging  # Добавляем импорт logging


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
    # Проверяем существование файла
    assert os.path.exists("test.log")
    os.remove("test.log")  # Очищаем после теста


def test_log_decorator_capsys(capsys):
    # Настраиваем логирование в консоль
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(message)s',
        handlers=[
            logging.StreamHandler()
        ]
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