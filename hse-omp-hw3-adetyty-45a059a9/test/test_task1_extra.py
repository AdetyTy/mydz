"""Тесты на требования README к задаче «Полином»."""

import pytest

from solution.task1 import Poly


@pytest.mark.parametrize("scalar", [3, 0.5, -1])
def test_poly_scalar_rmul(scalar: float) -> None:
    """Тест проверяет умножение числа на полином (отраженная операция)."""

    assert scalar * Poly([2, 4]) == Poly([2 * scalar, 4 * scalar])


def test_poly_readme_example() -> None:
    """Тест проверяет пример из README."""

    poly1 = Poly([1, 2, 3])
    poly2 = Poly([1, 2, 3])

    poly1 += poly2
    poly3 = 3 * poly1

    assert poly1 == Poly([2, 4, 6])
    assert poly3 == Poly([6, 12, 18])


def test_poly_setitem() -> None:
    """Тест проверяет изменение коэффициента по индексу, в том числе за пределами текущей степени."""

    poly = Poly([1, 2, 3])

    poly[1] = 5
    assert poly == Poly([1, 5, 3])

    poly[4] = 1
    assert poly == Poly([1, 5, 3, 0, 1])
    assert len(poly) == 4


def test_poly_str_and_repr_defined() -> None:
    """Тест проверяет, что __str__ и __repr__ переопределены."""

    poly = Poly([1, 2, 3])

    assert type(poly).__str__ is not object.__str__
    assert type(poly).__repr__ is not object.__repr__
    assert isinstance(str(poly), str)
    assert isinstance(repr(poly), str)
