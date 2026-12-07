from collections.abc import Callable
from random import Random

import pytest

from src.sorting import heap_sort, insertion_sort


@pytest.mark.parametrize('sort_function', [insertion_sort, heap_sort])
@pytest.mark.parametrize(
    'source, expected',
    [
        ([], []),
        ([6], [6]),
        ([46, 2], [2, 46]),
        ([1, 2, 3], [1, 2, 3]),
        ([5, 2, 1], [1, 2, 5]),
        ([20, 10, 20, 0], [0, 10, 20, 20]),
        ([-31, 1, -1, 0], [-31, -1, 0, 1]),
        ([2, 3, 4, 5, 1, 2 , 3 , 4 , 100, 20 ,10], [1, 2, 2, 3, 3, 4, 4, 5, 10, 20, 100])
    ]
)
def test_sorting_case(sort_function: Callable[[list[int]], None],source: list[int],expected: list[int]) -> None:
    '''Проверяет сортировку на месте и возврат None на заданных примерах'''
    values = source.copy()
    result = sort_function(values)  # type: ignore[func-returns-value]
    assert values == expected
    assert result is None

@pytest.mark.parametrize('sort_function', [insertion_sort, heap_sort])
def test_sorting_random_lists(sort_function: Callable[[list[int]], None]) -> None:
    '''Проверяет сортировки рандомного списка'''
    ran = Random(54)
    for i in range(20):
        values = [ran.randint(-1000, 1000) for i in range(50)]
        expected = sorted(values)
        result = sort_function(values)  # type: ignore[func-returns-value]
        assert values == expected
        assert result is None

@pytest.mark.parametrize('sort_function', [insertion_sort, heap_sort])
@pytest.mark.parametrize('source', [None, 5, '321', (3, 2, 1)])
def test_non_list(sort_function: Callable[[list[int]], None],source: object) -> None:
    '''Проверяет ошибку для аргумента, который не список'''
    with pytest.raises(TypeError):
        sort_function(source)  # type: ignore[arg-type]

@pytest.mark.parametrize('sort_function', [insertion_sort, heap_sort])
@pytest.mark.parametrize('source',[['x'], [1, 2.5], [2, 1, 'x'], [3, None, 1]])
def test_invalid_elements(sort_function: Callable[[list[int]], None],source: list[object],) -> None:
    '''Тест ошибки для элементов списка'''
    values = source.copy()
    with pytest.raises(TypeError):
        sort_function(values)  # type: ignore[arg-type]
    assert values == source
