"""Тесты на требования README к задаче «Много аргументов»."""

import ast
import inspect
import itertools

import pytest

from solution import task3


def test_product_without_itertools(monkeypatch: pytest.MonkeyPatch) -> None:
    """Тест проверяет, что product не использует itertools.product."""

    assert all(value is not itertools.product for value in vars(task3).values())

    def forbidden(*args, **kwargs):
        pytest.fail("itertools.product использовать нельзя")

    monkeypatch.setattr(itertools, "product", forbidden)
    assert task3.product({1, 2}, {3}) == {(1, 3), (2, 3)}


def test_lcm_without_raise() -> None:
    """Тест проверяет, что lcm работает и не бросает исключение самостоятельно."""

    assert task3.lcm(4, 6) == 12
    tree = ast.parse(inspect.getsource(task3.lcm))
    assert not any(isinstance(node, ast.Raise) for node in ast.walk(tree))
