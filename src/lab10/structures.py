from collections import deque


def stack_push(st, item) -> None:
    """Добавляет элемент на вершину стека за амортизированное O(1)"""
    st.append(item)


def stack_pop(st):
    """Снимает и возвращает вершину стека за амортизированное O(1)"""
    if stack_is_empty(st):
        raise IndexError("Нельзя снять элемент с пустого стека")
    return st.pop()


def stack_peek(st):
    """Возвращает вершину стека или None для пустого стека за O(1)"""
    return st[-1] if st else None


def stack_is_empty(st) -> bool:
    """Проверяет, пуст ли стек, за O(1)"""
    return not st


def queue_enqueue(q: deque, item) -> None:
    """Добавляет элемент в конец очереди за O(1)"""
    q.append(item)


def queue_dequeue(q: deque):
    """Извлекает и возвращает первый элемент очереди за O(1)"""
    if queue_is_empty(q):
        raise IndexError("Нельзя извлечь элемент из пустой очереди")
    return q.popleft()


def queue_peek(q: deque):
    """Возвращает первый элемент или None для пустой очереди за O(1)"""
    return q[0] if q else None


def queue_is_empty(q: deque) -> bool:
    """Проверяет, пуста ли очередь, за O(1)"""
    return not q


def is_balanced(s: str) -> bool:
    """В худшем случае работает за O(n)"""
    closing = {")": "(", "]": "[", "}": "{"}
    stack = []
    for char in s:
        if char in "([{":
            stack_push(stack, char)
        elif char in closing:
            if stack_is_empty(stack) or stack_pop(stack) != closing[char]:
                return False
    return stack_is_empty(stack)
