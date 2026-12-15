import logging
from functools import wraps

logger = logging.getLogger("recipescli")


def log_calls(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        logger.debug(f"Вызов функции: {func.__name__}")

        result = func(*args, **kwargs)
        logger.debug(f"Результат: {result}")
        return result

    return wrapper


def count_calls(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1

        return func(*args, **kwargs)

    wrapper.call_count = 0
    return wrapper


def retry(times=3):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt == times - 1:
                        raise

        return wrapper

    return decorator
