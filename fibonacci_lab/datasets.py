from random import Random


def _validate_size(size: int) -> None:
    if type(size) is not int:
        raise TypeError("Размер набора должен быть целым числом.")
    if size < 0:
        raise ValueError("Размер набора должен быть неотрицательным.")


# Генерирует случайные целые числа от -size до size включительно.
def random_values(size: int, seed: int | None = None) -> list[int]:
    _validate_size(size)
    random = Random(seed)
    return [random.randint(-size, size) for _ in range(size)]


# Генерирует значения по возрастанию.
def sorted_values(size: int) -> list[int]:
    _validate_size(size)
    return list(range(size))


# Генерирует те же значения по убыванию.
def reversed_values(size: int) -> list[int]:
    _validate_size(size)
    return list(range(size - 1, -1, -1))


# Меняет местами несколько непересекающихся пар соседей.
def nearly_sorted_values(size: int, seed: int | None = None) -> list[int]:
    values = sorted_values(size)
    if size < 2:
        return values

    random = Random(seed)
    pair_starts = range(0, size - 1, 2)
    swap_count = max(1, size // 100)
    for index in random.sample(pair_starts, swap_count):
        values[index], values[index + 1] = values[index + 1], values[index]
    return values


# Использует только пять значений, поэтому в больших наборах много повторов.
def duplicate_values(size: int, seed: int | None = None) -> list[int]:
    _validate_size(size)
    random = Random(seed)
    return [random.randrange(5) for _ in range(size)]
