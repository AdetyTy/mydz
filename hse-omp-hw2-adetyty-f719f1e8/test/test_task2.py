"""Тесты для задачи «Что-то пошло не так»."""

import pytest

from solution.task2 import factory


@pytest.mark.parametrize("n", [2, 5, 10])
def test_factory(n: int) -> None:
    """Тест проверяет, что каждая функция возвращает свой номер."""

    assert [func() for func in factory(n)] == list(range(n))
