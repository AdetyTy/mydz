"""Тесты на требования README к задаче «Повторная попытка»."""

import pytest

from solution.task4 import retry


def test_retry_passes_arguments_and_result() -> None:
    """Тест проверяет, что аргументы доходят до функции, а результат возвращается."""

    @retry(ValueError, max_attempt=3)
    def add(a, b):
        return a + b

    assert add(40, b=2) == 42


def test_retry_respects_max_attempt() -> None:
    """Тест проверяет, что после максимального числа попыток функция больше не вызывается."""

    call_count = 0

    @retry(ValueError, max_attempt=5)
    def always_raise():
        nonlocal call_count
        call_count += 1
        raise ValueError

    with pytest.raises(ValueError):
        always_raise()

    # Первый вызов можно считать попыткой или не считать: подходит и 5, и 6.
    assert call_count in (5, 6)
