"""Два контекстных менеджера для измерения времени выполнения."""

from contextlib import contextmanager
from time import perf_counter


class cm_timer_1:
    def __enter__(self):
        self.start = perf_counter()

    def __exit__(self, exception_type, exception, traceback):
        print(f"time: {perf_counter() - self.start:.1f}")
        return False


@contextmanager
def cm_timer_2():
    start = perf_counter()
    try:
        yield
    finally:
        print(f"time: {perf_counter() - start:.1f}")


if __name__ == "__main__":
    with cm_timer_1():
        sum(range(100000))

    with cm_timer_2():
        sum(range(100000))
