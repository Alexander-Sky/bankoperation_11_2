import logging
import os
from functools import wraps
from typing import Callable, Any, Optional


def log(filename: Optional[str] = None) -> Callable:
    """
    Декоратор для логирования вызовов функций.

    Параметры:
    filename (Optional[str]): Путь к файлу для записи логов.
        Если не указан, логи будут выводиться в консоль.

    Декоратор добавляет логирование:
    - Записывает вызов функции
    - Записывает успешный результат выполнения
    - Обрабатывает ошибки и записывает их в лог

    Пример использования:
    @log('app.log')
    def my_function():
        return "success"
    """

    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            logger = logging.getLogger(__name__)

            try:
                if filename:
                    # Создаем директорию, если она не существует
                    os.makedirs(os.path.dirname(filename), exist_ok=True)

                    # Настраиваем хендлер для файла с кодировкой UTF-8
                    file_handler = logging.FileHandler(filename, encoding='utf-8')
                    formatter = logging.Formatter('%(asctime)s - %(message)s')
                    file_handler.setFormatter(formatter)

                    # Добавляем хендлер к логгеру
                    if not any(isinstance(h, logging.FileHandler) for h in logger.handlers):
                        logger.addHandler(file_handler)
                else:
                    # Настраиваем консольный вывод
                    if not logger.hasHandlers():
                        console_handler = logging.StreamHandler()
                        formatter = logging.Formatter('%(asctime)s - %(message)s')
                        console_handler.setFormatter(formatter)
                        logger.addHandler(console_handler)

                logger.setLevel(logging.INFO)

                logger.info(f"Вызов функции {func.__name__}")
                result = func(*args, **kwargs)
                logger.info(f"{func.__name__} ok")
                return result

            except Exception as e:
                logger.error(
                    f"{func.__name__} error: {str(e)}. "
                    f"Inputs: {args}, {kwargs}"
                )
                raise
            finally:
                # Удаляем хендлер после выполнения
                if filename:
                    for handler in logger.handlers[:]:
                        if isinstance(handler, logging.FileHandler):
                            handler.close()
                            logger.removeHandler(handler)

        return wrapper

    return decorator