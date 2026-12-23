"""Тесты на требования README к задаче «Heap + Iterator»."""

from solution.task3 import Heap, HeapIterator


def test_iter_returns_heap_iterator() -> None:
    """Тест проверяет, что __iter__ возвращает экземпляр HeapIterator."""

    heap = Heap()
    heap.push(1)

    assert isinstance(iter(heap), HeapIterator)


def test_iter_does_not_touch_heap_data() -> None:
    """Тест проверяет, что итерация не меняет внутренний список кучи."""

    heap = Heap()
    for v in [5, 2, 8, 1, 9, 3]:
        heap.push(v)
    before = list(heap.data)

    assert list(heap) == [1, 2, 3, 5, 8, 9]
    assert heap.data == before


def test_repr_shows_data() -> None:
    """Тест проверяет формат __repr__ из README."""

    heap = Heap()
    heap.push(2)
    heap.push(1)

    assert repr(heap) == f"Heap({heap.data})"
