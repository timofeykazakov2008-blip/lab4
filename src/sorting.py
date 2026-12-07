def insertion_sort(values: list[int]) -> None:
    '''Сортирует список целых чисел по возрастанию соседними обменами'''
    ls = values
    if not isinstance(values, list):
        raise TypeError("Ожидается список")
    for value in values:
        if not isinstance(value, int):
            raise TypeError("Все элементы списка должны быть целыми числами")
    for i in range(1, len(ls)):
        while i > 0 and ls[i] < ls[i-1]:
            step = ls[i-1]
            ls[i-1] = ls[i]
            ls[i] = step
            i-=1

def down(values: list[int], root: int, size: int) -> None:
    '''Восстанавливает максимальную кучу просеиванием от root вниз'''
    while True:
        largest = root
        left = 2 * root + 1
        right = 2 * root + 2
        if left < size and values[left] > values[largest]:
            largest = left
        if right < size and values[right] > values[largest]:
            largest = right
        if largest == root:
            return
        values[root], values[largest] = values[largest], values[root]
        root = largest


def heap_sort(values: list[int]) -> None:
    '''Сортирует список целых чисел по возрастанию с помощью кучи'''
    if not isinstance(values, list):
        raise TypeError("Ожидается список")
    for value in values:
        if not isinstance(value, int):
            raise TypeError("Все элементы списка должны быть целыми числами")
    size = len(values)
    for root in range(size // 2 - 1, -1, -1):
        down(values, root, size)

    for end in range(size - 1, 0, -1):
        values[0], values[end] = values[end], values[0]
        down(values, 0, end)