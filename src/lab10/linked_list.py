class Node:
    def __init__(self, value, next = None):
        self.value = value
        self.next = next


def ll_from_list(values: list) -> Node | None:
    """Строит односвязный список из n значений за O(n)"""
    head = None
    for value in reversed(values):
        head = ll_prepend(head, value)
    return head


def ll_to_list(head: Node | None) -> list:
    """Собирает значения n узлов в обычный список за O(n)"""
    values = []
    current = head
    while current is not None:
        values.append(current.value)
        current = current.next
    return values


def ll_length(head: Node | None) -> int:
    """Считает n узлов за O(n)"""
    length = 0
    current = head
    while current is not None:
        length += 1
        current = current.next
    return length


def ll_prepend(head: Node | None, value) -> Node:
    """Добавляет узел в начало за O(1)"""
    return Node(value, head)


def ll_append(head: Node | None, value) -> Node:
    """Добавляет узел в конец списка из n узлов за O(n)"""
    if head is None:
        return Node(value)

    current = head
    while current.next is not None:
        current = current.next
    current.next = Node(value)
    return head


def ll_insert(head: Node | None, idx: int, value) -> Node:
    """Вставка в начало занимает O(1) и до O(n) в списке из n узлов"""
    if idx == 0:
        return ll_prepend(head, value)
    if idx < 0:
        raise IndexError(f"Индекс вставки вне диапазона: {idx}")

    previous = head
    for _ in range(idx - 1):
        if previous is None:
            break
        previous = previous.next
    if previous is None:
        raise IndexError(f"Индекс вставки вне диапазона: {idx}")
    previous.next = Node(value, previous.next)
    return head


def ll_remove(head: Node | None, value) -> Node | None:
    """Удаляет первое совпадение в списке из n узлов. В худшем случае требует O(n) времени"""
    previous = None
    current = head
    while current is not None:
        if current.value == value:
            if previous is None:
                return current.next
            previous.next = current.next
            return head
        previous = current
        current = current.next
    raise ValueError(f"Значение отсутствует в списке: {value!r}")


def ll_reverse(head: Node | None) -> Node | None:
    """Разворачивает n узлов на месте за O(n)"""
    previous = None
    current = head
    while current is not None:
        next_node = current.next
        current.next = previous
        previous = current
        current = next_node
    return previous


def ll_repr(head: Node | None) -> str:
    """Форматирует n узлов в строку за O(n)"""
    parts = []
    current = head
    while current is not None:
        parts.append(f"[{current.value}]")
        current = current.next
    parts.append("None")
    return " -> ".join(parts)
