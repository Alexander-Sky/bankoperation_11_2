from unittest.mock import patch

import pytest

from src.decorators import log


# Пример функции для тестирования
@log()
def test_function(x: int, y: int) -> int:
    return x + y


@log(filename="test.log")
def test_function_with_file(x: int, y: int) -> int:
    return x + y


def test_log_decorator_success():
    with patch("logging.info") as mock_log:
        result = test_function(1, 2)
        assert result == 3
        mock_log.assert_called()


def test_log_decorator_file():
    with patch("logging.info") as mock_log:
        result = test_function_with_file(1, 2)
        assert result == 3
        mock_log.assert_called()


def test_log_decorator_error():
    @log()
    def failing_function():
        raise ValueError("Test error")

    with patch("logging.error") as mock_error:
        with pytest.raises(ValueError):
            failing_function()
        mock_error.assert_called()


def test_log_decorator_capsys(capsys):
    test_function(1, 2)
    captured = capsys.readouterr()
    assert "Вызов функции test_function" in captured.out
    assert "успешно выполнена" in captured.out
