import logging
import pytest

from src.recipescli.decorators.tools import (
    log_calls,
    count_calls,
    retry,
)


def test_log_calls(caplog):
    @log_calls
    def say_hello():
        return "Привет"

    with caplog.at_level(logging.DEBUG, logger="recipescli"):
        result = say_hello()

    assert result == "Привет"
    assert "Вызов функции" in caplog.text
    assert "Привет" in caplog.text


def test_count_calls():
    @count_calls
    def cook():
        return "Готово"

    cook()
    cook()
    cook()

    # Предполагаем, что count_calls добавляет атрибут call_count к функции
    assert cook.call_count == 3


@pytest.mark.parametrize("max_attempts,expected_attempts", [(3, 3), (2, 2)])
def test_retry(max_attempts, expected_attempts):
    attempts = [0]

    @retry(times=max_attempts)
    def unstable_function():
        attempts[0] += 1
        if attempts[0] < max_attempts:
            raise ValueError("Ошибка")
        return "Успех"

    result = unstable_function()
    assert result == "Успех"
    assert attempts[0] == expected_attempts


@pytest.mark.parametrize("max_attempts", [3, 2])
def test_retry_all_attempts_failed(max_attempts):
    attempts = [0]

    @retry(times=max_attempts)
    def failing_function():
        attempts[0] += 1
        raise ValueError("Ошибка приготовления")

    with pytest.raises(ValueError, match="Ошибка приготовления"):
        failing_function()

    assert attempts[0] == max_attempts


def test_wraps_preserves_function_metadata():
    @log_calls
    def cook_recipe():
        """Приготовление рецепта."""
        return "Готово"

    assert cook_recipe.__name__ == "cook_recipe"
    assert cook_recipe.__doc__ == "Приготовление рецепта."
