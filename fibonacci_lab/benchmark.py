import csv
import sys
from statistics import median
from time import perf_counter

from fibonacci_lab.datasets import (
    duplicate_values,
    nearly_sorted_values,
    random_values,
    reversed_values,
    sorted_values,
)
from fibonacci_lab.sorting import insertion_sort, merge_sort

SIZES = (100, 1_000, 10_000)
REPEATS = 5
SEED = 42


# Готовит все наборы для одного размера до начала замеров.
def _make_datasets(size: int) -> dict[str, list[int]]:
    return {
        "random": random_values(size, SEED),
        "sorted": sorted_values(size),
        "reversed": reversed_values(size),
        "nearly_sorted": nearly_sorted_values(size, SEED),
        "duplicates": duplicate_values(size, SEED),
    }


# Копирует вход перед каждым замером и возвращает медианное время.
def _measure_sort(sort, values: list[int]) -> float:
    times = []
    for _ in range(REPEATS):
        sample = values.copy()
        start = perf_counter()
        sort(sample)
        times.append(perf_counter() - start)
    return median(times)


# Записывает сырые результаты в CSV. Вывод можно перенаправить в файл.
def main() -> None:
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["dataset", "size", "algorithm", "repeats", "seed", "median_seconds"])

    algorithms = (insertion_sort, merge_sort)
    for size in SIZES:
        datasets = _make_datasets(size)
        for name, values in datasets.items():
            for sort in algorithms:
                seconds = _measure_sort(sort, values)
                writer.writerow([name, size, sort.__name__, REPEATS, SEED, f"{seconds:.9f}"])


if __name__ == "__main__":
    main()
