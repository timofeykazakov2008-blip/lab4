from __future__ import annotations

import csv
import sys
from collections.abc import Callable
from statistics import median
from time import perf_counter

from src.generators import (
    duplicates_dataset,
    minsorted_dataset,
    random_data,
    reversed_dataset,
    sorted_dataset,
)
from src.sorting import heap_sort, insertion_sort


def measure_sort(sort_function: Callable[[list[int]], None],source: list[int],repeats: int = 5) -> float:
    '''Сортировка списков'''
    if repeats < 5:
        raise ValueError("Нужно не менее пяти повторов")
    ideal = sorted(source)
    spis: list[float] = []
    for i in range(repeats):
        values = source.copy()
        start = perf_counter()
        sort_function(values)
        time = perf_counter() - start
        if values != ideal:
            raise RuntimeError("Сортировка дала неверный результат")
        spis.append(time)
    return median(spis)

def run_mark(sizes: tuple[int, ...] = (100, 1000, 10000),repeats: int = 5,seed: int = 54) -> None:
    '''Запуск сортировок, составление csv файла'''
    generators = (
        ("random", random_data),
        ("sorted", sorted_dataset),
        ("reversed", reversed_dataset),
        ("nearly_sorted", minsorted_dataset),
        ("duplicates", duplicates_dataset),
    )
    algorithms = (
        ("insertion_sort", insertion_sort),
        ("heap_sort", heap_sort),
    )
    writer = csv.writer(sys.stdout)
    writer.writerow(("dataset", "size", "algorithm", "repeats", "median_seconds"))
    for size in sizes:
        for dataset_name, generator in generators:
            source = generator(size, seed)
            for algorithm_name, sort_function in algorithms:
                before = measure_sort(sort_function, source, repeats)
                writer.writerow((dataset_name,size,algorithm_name,repeats,f"{before:.9f}"))
                sys.stdout.flush()