import timeit
from pathlib import Path

from src.lab04.io_txt_csv import write_csv
from src.lab10 import structures
from src.lab10.linked_list import ll_prepend


def bench_queue(n: int) -> tuple[float, float]:
    lst = list(range(n))
    dq = structures.deque(range(n))
    t_list = timeit.timeit(lambda: lst.pop(0), number=n)
    t_deque = timeit.timeit(lambda: dq.popleft(), number=n)
    return t_list, t_deque


def bench_prepend(n: int) -> tuple[float, float]:
    values = []
    list_items = iter(range(n))
    head = None
    linked_items = iter(range(n))

    def prepend_linked():
        nonlocal head
        head = ll_prepend(head, next(linked_items))

    t_list = timeit.timeit(lambda: values.insert(0, next(list_items)), number=n)
    t_linked = timeit.timeit(prepend_linked, number=n)
    return t_list, t_linked


def main() -> None:
    header = ("operation", "n", "list_s", "deque_or_ll_s", "list_over_deque_or_ll")
    rows = []
    for operation, benchmark in (("queue", bench_queue), ("prepend", bench_prepend)):
        for n in (10_000, 100_000):
            list_time, other_time = benchmark(n)
            rows.append(
                (operation, n, f"{list_time:.9f}", f"{other_time:.9f}", f"{list_time / other_time:.3f}")
            )

    path = Path(__file__).resolve().parents[2] / "data" / "lab10" / "bench.csv"
    path.parent.mkdir(parents=True, exist_ok=True)
    write_csv(rows, path, header)

    print(f"{'Операция':<10} {'n':>7} {'list, с':>13} {'deque/ll, с':>13} {'Во сколько раз':>15}")
    for operation, n, list_time, other_time, ratio in rows:
        print(f"{operation:<10} {n:>7} {list_time:>13} {other_time:>13} {ratio:>15}")


if __name__ == "__main__":
    main()
