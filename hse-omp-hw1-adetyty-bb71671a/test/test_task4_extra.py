import pytest

from solution.task4 import matrix_product


@pytest.mark.parametrize(
    "mat_a, mat_b",
    [
        ([[1, 2]], [[1, 2]]),
        ([[1, 2, 3], [4, 5, 6]], [[1, 2], [3, 4]]),
        ([[1]], [[1, 2], [3, 4]]),
    ],
)
def test_matrix_product_incompatible_raises(mat_a, mat_b):
    # README: если матрицы нельзя перемножить, сгенерировать исключение.
    with pytest.raises(Exception) as exc:  # noqa: B017, PT011
        matrix_product(mat_a, mat_b)
    assert not isinstance(exc.value, NotImplementedError), "задача не решена"
