import pytest

from src.mark import measure_sort
from src.sorting import heap_sort, insertion_sort


def test_measure_sort_result() -> None:
    '''Проверяет числовое время и сохранность исходного списка'''
    for sort_function in (insertion_sort, heap_sort):
        source = [9, 10, 2]
        seconds = measure_sort(sort_function, source, repeats=5)
        assert isinstance(seconds, float)
        assert seconds >= 0
        assert source == [9, 10, 2]

@pytest.mark.parametrize('repeats', [0, 2, 4])
def test_measure_sort_few_repeats(repeats: int) -> None:
    '''Проверяет ошибку при повторах меньше 5'''
    with pytest.raises(ValueError):
        measure_sort(insertion_sort, [8, 1, 2], repeats)

def _wrong_sort(values: list[int]) -> None:
    '''Оставляет список без изменений для проверки неработающей сортировки'''

def test_measure_sort_wrong_result() -> None:
    '''Проверяет обнаружение неверного результата сортировки'''
    with pytest.raises(RuntimeError):
        measure_sort(_wrong_sort, [7, 4, 3])