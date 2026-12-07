from src.recipescli.decorators.tools import (
    log_calls,
    count_calls,
    retry
)

def test_log_calls(capsys):
    @log_calls
    def say_hello():
        return "Привет"

    result = say_hello()

    captured = capsys.readouterr()

    assert result == "Привет"
    assert "Вызов функции" in captured.out
    assert "Привет" in captured.out

def test_count_calls():
    @count_calls
    def cook():
        return "Готово"

    cook()
    cook()
    cook()

    assert cook.call_count == 3

def test_retry():
    attempts = [0]

    @retry(times=3)
    def unstable_function():
        attempts[0] += 1

        if attempts[0] < 3:
            raise ValueError("Ошибка")

        return "Успех"

    result = unstable_function()

    assert result == "Успех"
    assert attempts[0] == 3