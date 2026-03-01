import logging
from functools import wraps
from typing import Any, Callable


def log(filename: str = None) -> Callable:
    """
    Декоратор для логирования выполнения функций.

    :param filename: имя файла для записи логов (None для вывода в консоль)
    """

    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            try:
                # Настройка логирования
                if filename:
                    logging.basicConfig(
                        filename=filename,
                        level=logging.INFO,
                        format="%(asctime)s - %(message)s",
                    )
                else:
                    logging.basicConfig(
                        level=logging.INFO, format="%(asctime)s - %(message)s"
                    )

                # Логируем начало выполнения
                logging.info(
                    f"Вызов функции {func.__name__} с параметрами {args}, {kwargs}"
                )

                # Выполняем функцию
                result = func(*args, **kwargs)

                # Логируем успешный результат
                logging.info(f"Функция {func.__name__} успешно выполнена")
                return result

            except Exception as e:
                # Логируем ошибку
                logging.error(
                    f"Ошибка в функции {func.__name__}: {str(e)}. "
                    f"Входные параметры: {args}, {kwargs}"
                )
                raise

        return wrapper

    return decorator
