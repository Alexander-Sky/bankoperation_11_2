import logging
import os
from functools import wraps
from typing import Callable, Any, Optional


def log(filename: Optional[str] = None) -> Callable:
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            try:
                if filename:
                    # Создаем директорию, если она не существует
                    os.makedirs(os.path.dirname(filename), exist_ok=True)

                    # Добавляем проверку существования директории
                    if not os.path.exists(os.path.dirname(filename)):
                        raise FileNotFoundError(f"Директория не существует: {os.path.dirname(filename)}")

                    logging.basicConfig(
                        filename=filename,
                        level=logging.INFO,
                        format='%(asctime)s - %(message)s'
                    )
                else:
                    logging.basicConfig(
                        level=logging.INFO,
                        format='%(asctime)s - %(message)s'
                    )

                logging.info(f"Вызов функции {func.__name__}")
                result = func(*args, **kwargs)
                logging.info(f"{func.__name__} ok")
                return result

            except Exception as e:
                logging.error(
                    f"{func.__name__} error: {str(e)}. "
                    f"Inputs: {args}, {kwargs}"
                )
                raise

        return wrapper

    return decorator