def _validate_values(values: list[int]) -> None:
    if not isinstance(values, list):
        raise TypeError("Для сортировки нужен список.")
    for value in values:
        if type(value) is not int:
            raise TypeError("В списке должны быть только целые числа.")


# Вставляет очередное число на его место в уже отсортированной части копии.
def insertion_sort(values: list[int]) -> list[int]:
    _validate_values(values)
    result = values.copy()

    for index in range(1, len(result)):
        value = result[index]
        position = index

        while position > 0 and result[position - 1] > value:
            result[position] = result[position - 1]
            position -= 1

        result[position] = value

    return result


# Объединяет два отсортированных списка в один.
def _merge(left: list[int], right: list[int]) -> list[int]:
    result = []
    left_index = 0
    right_index = 0

    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            result.append(left[left_index])
            left_index += 1
        else:
            result.append(right[right_index])
            right_index += 1

    result.extend(left[left_index:])
    result.extend(right[right_index:])
    return result


# Делит список на две части, сортирует их и сливает результаты.
def _merge_sort(values: list[int]) -> list[int]:
    if len(values) <= 1:
        return values.copy()

    middle = len(values) // 2
    left = _merge_sort(values[:middle])
    right = _merge_sort(values[middle:])
    return _merge(left, right)


# Проверяет вход один раз и возвращает новый отсортированный список.
def merge_sort(values: list[int]) -> list[int]:
    _validate_values(values)
    return _merge_sort(values)
