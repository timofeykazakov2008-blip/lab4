import pytest

from src.generators import (
    duplicates_dataset,
    minsorted_dataset,
    random_data,
    reversed_dataset,
    sorted_dataset,
)


@pytest.mark.parametrize("size", [0, 1, 2, 100])
def test_size_and_seed(size: int) -> None:
    '''Проверка размера и работы генераторов'''
    for generator in (random_data, sorted_dataset, reversed_dataset, minsorted_dataset, duplicates_dataset):
        first = generator(size, 54)
        second = generator(size, 54)
        assert len(first) == size
        assert first == second

def test_different_seeds() -> None:
    '''Проверка различия списков по seed'''
    first = random_data(100, 52)
    second = random_data(100, 67)
    assert first != second

def test_sorted_dataset() -> None:
    '''Проверка совпадения списков по seed'''
    source = random_data(50, 54)
    result = sorted_dataset(50, 54)
    assert result == sorted(source)

def test_reversed_dataset() -> None:
    '''Проверка содержимого обратного списка'''
    source = random_data(100, 54)
    result = reversed_dataset(100, 54)
    assert result == sorted(source, reverse=True)

def test_minsorted_dataset() -> None:
    '''Проверка содержимого списка с минимальным отклонением'''
    source = sorted_dataset(100, 54)
    result = minsorted_dataset(100, 54)
    assert sorted(result) == source and result != source

def test_duplicates_dataset() -> None:
    '''Проверка содержимого списка с минимальным различием элементов'''
    values = duplicates_dataset(100, 54)
    assert len(values) == 100
    assert len(set(values)) <= 5

def test_generators_negative_size() -> None:
    '''Проверка невозможного размера'''
    for generator in (random_data, sorted_dataset, reversed_dataset, minsorted_dataset, duplicates_dataset):
        with pytest.raises(ValueError):
            generator(-1, 54)