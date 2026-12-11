# Допустимые номера элементов: 0, 1, 2 и так далее.
def _validate_index(n: int) -> None:
    if type(n) is not int:
        raise TypeError("Номер элемента должен быть целым числом.")
    if n < 0:
        raise ValueError("Номер элемента должен быть неотрицательным.")


# Последовательно вычисляет числа Фибоначчи от F(0) до F(n).
def fibonacci_iterative(n: int) -> int:
    _validate_index(n)
    current = 0
    next_value = 1

    for _ in range(n):
        current, next_value = next_value, current + next_value

    return current


# Возвращает пару F(n), F(n + 1) одним рекурсивным вызовом на шаг.
def _fibonacci_pair(n: int) -> tuple[int, int]:
    if n == 0:
        return 0, 1

    previous, current = _fibonacci_pair(n - 1)
    return current, previous + current


# Проверяет аргумент и возвращает первое число из рекурсивно вычисленной пары.
def fibonacci_recursive(n: int) -> int:
    _validate_index(n)
    current, _ = _fibonacci_pair(n)
    return current
