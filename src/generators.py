from random import Random

from src.sorting import heap_sort


def _validate_size(size: int) -> None:
    '''Функция проверки правильной длины'''
    if not isinstance(size, int):
        raise TypeError("Размер должен быть целым числом")
    if size < 0:
        raise ValueError("Размер должен быть неотрицательным")

def random_data(size: int, seed: int | None = None) -> list[int]:
    '''Список с рандомными значениями по seed'''
    _validate_size(size)
    ran = Random(seed)
    return [ran.randint(-1000, 1000) for i in range(size)]

def sorted_dataset(size: int, seed: int | None = None) -> list[int]:
    '''Список в отсортированными значениями'''
    values = random_data(size, seed)
    heap_sort(values)
    return values

def reversed_dataset(size: int, seed: int | None = None) -> list[int]:
    '''Перевернутый отсортированный список'''
    values = sorted_dataset(size, seed)
    values.reverse()
    return values

def minsorted_dataset(size: int,seed: int | None = None) -> list[int]:
    '''Список с минимальным отклонением от сортированного'''
    values = sorted_dataset(size, seed)
    if size < 2:
        return values
    ran = Random(seed)
    swaps = max(1, size // 15)
    for i in range(swaps):
        first, second = ran.sample(range(size), 2)
        values[first], values[second] = values[second], values[first]
    return values

def duplicates_dataset(size: int, seed: int | None = None) -> list[int]:
    '''Список с малым количеством отличающихся элементов'''
    _validate_size(size)
    ran = Random(seed)
    return [ran.randint(-2, 2) for i in range(size)]