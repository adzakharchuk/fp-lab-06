"""Базові замикання."""

from collections.abc import Callable


def make_counter(start: int = 0) -> Callable[[], int]:
    """Лічильник викликів: стан утримується в замиканні через nonlocal."""
    value = start

    def inc() -> int:
        nonlocal value
        value += 1
        return value

    return inc


def make_logger(
    prefix: str, sink: Callable[[str], None] = print
) -> Callable[[str], None]:
    """Логер з префіксом; вихідна функція sink ін'єктується."""

    def log(msg: str) -> None:
        sink(f"[{prefix}] {msg}")

    return log
