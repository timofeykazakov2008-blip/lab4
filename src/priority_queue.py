class PriorityQueue:
    def __init__(self) -> None:
        '''создание'''
        self._heap: list[int] = []
    def push(self, value: int) -> None:
        '''добавление в очередь'''
        if not isinstance(value, int):
            raise TypeError("Элемент должен быть целым числом")
        self._heap.append(value)
        self.sort_up(len(self._heap) - 1)
    def pop(self) -> int:
        '''удадение из очереди'''
        if not self._heap:
            raise IndexError("Очередь пуста")
        min = self._heap[0]
        last = self._heap.pop()
        if self._heap:
            self._heap[0] = last
            self.sort_down(0)
        return min
    def peek(self) -> int:
        '''просмотр пика'''
        if not self._heap:
            raise IndexError("Очередь пуста")
        return self._heap[0]
    def __len__(self) -> int:
        '''функция длины очереди'''
        return len(self._heap)
    def sort_up(self, index: int) -> None:
        '''сортировка очереди вверх'''
        while index > 0:
            parent = (index - 1) // 2
            if self._heap[parent] <= self._heap[index]:
                return
            self._heap[parent], self._heap[index] = self._heap[index], self._heap[parent]
            index = parent
    def sort_down(self, index: int) -> None:
        '''сортировка очереди вниз'''
        size = len(self._heap)
        while True:
            min = index
            left = 2 * index + 1
            right = 2 * index + 2
            if left < size and self._heap[left] < self._heap[min]:
                min = left
            if right < size and self._heap[right] < self._heap[min]:
                min = right
            if min == index:
                return
            self._heap[index], self._heap[min] = self._heap[min], self._heap[index]
            index = min
