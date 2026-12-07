import pytest

from src.priority_queue import PriorityQueue


def test_empty_queue() -> None:
    '''Проверяет нулевую длину и ложное значение новой очереди'''
    queue = PriorityQueue()
    assert len(queue) == 0
    assert not queue

def test_push_and_peek() -> None:
    '''Тест добавления и просмотра минимума без'''
    queue = PriorityQueue()
    assert queue.push(5) is None  # type: ignore[func-returns-value]
    assert len(queue) == 1
    assert queue.peek() == 5
    assert len(queue) == 1
    queue.push(2)
    assert queue.peek() == 2
    assert len(queue) == 2

@pytest.mark.parametrize(
    'values',
    [
        [3],
        [1, 2, 8, 5],
        [8, 3, 2, 1],
        [1, 1, 1],
        [-3, 0, -2, 2, -3],
    ]
)
def test_pop_order(values: list[int]) -> None:
    '''Тест удаления'''
    queue = PriorityQueue()
    for value in values:
        queue.push(value)
    result = [queue.pop() for i in range(len(values))]
    assert result == sorted(values)
    assert len(queue) == 0
    assert not queue

def test_push_and_pop() -> None:
    '''Тест добавления и удаления очередно'''
    queue = PriorityQueue()
    for value in [4, 2, 7]:
        queue.push(value)
    assert queue.pop() == 2
    queue.push(1)
    assert queue.pop() == 1
    assert queue.pop() == 4
    assert queue.pop() == 7
    assert not queue

def test_pop_empty_queue() -> None:
    '''Тест ошибки удаления из пустой очереди'''
    queue = PriorityQueue()
    with pytest.raises(IndexError):
        queue.pop()

def test_peek_empty_queue() -> None:
    '''Провркк ошибки при просмотре пика пустой очереди'''
    queue = PriorityQueue()
    with pytest.raises(IndexError):
        queue.peek()

@pytest.mark.parametrize('value', ['5', 1.5, None])
def test_push_invalid_type(value: object) -> None:
    '''Проверяет неверный тип без изменения длины и минимума'''
    queue = PriorityQueue()
    queue.push(4)
    queue.push(2)
    with pytest.raises(TypeError):
        queue.push(value)  # type: ignore[arg-type]
    assert len(queue) == 2
    assert queue.pop() == 2

def test_queues_are_independent() -> None:
    '''Тест двух независимых очередей'''
    first = PriorityQueue()
    second = PriorityQueue()
    first.push(5)
    assert len(first) == 1
    assert len(second) == 0

def _assert_min_heap(queue: PriorityQueue) -> None:
    '''Проверяет, что каждый родитель не больше своих детей'''
    for child in range(1, len(queue._heap)):
        parent = (child - 1) // 2
        assert queue._heap[parent] <= queue._heap[child]


def test_heap_invariant() -> None:
    '''Проверяет минимальную кучу после добавлений и извлечений'''
    queue = PriorityQueue()
    for value in [3, 5, 9, 7, 2, 1, 8]:
        queue.push(value)
        _assert_min_heap(queue)
    while queue:
        queue.pop()
        _assert_min_heap(queue)
