# Последний добавленный элемент извлекается первым.
class Stack:
    def __init__(self) -> None:
        self._items = []

    def push(self, item: object) -> None:
        self._items.append(item)

    def pop(self) -> object:
        if not self._items:
            raise IndexError("Стек пуст.")
        return self._items.pop()

    def peek(self) -> object:
        if not self._items:
            raise IndexError("Стек пуст.")
        return self._items[-1]

    def __len__(self) -> int:
        return len(self._items)

    def __bool__(self) -> bool:
        return bool(self._items)
