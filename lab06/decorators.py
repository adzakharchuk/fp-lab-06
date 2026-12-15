"""Параметризовані декоратори: timed та rate_limit."""

import functools
import time
from collections import deque
from collections.abc import Callable
from typing import Literal, ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")


class RateLimitExceeded(Exception):
    """Перевищено допустиму кількість викликів у часовому вікні."""


def timed(
    label: str | None = None,
    *,
    unit: Literal["s", "ms", "us"] = "ms",
    logger: Callable[[str], None] = print,
    clock: Callable[[], float] = time.perf_counter,
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Логує час виконання функції (навіть при винятку)."""
    factor = {"s": 1.0, "ms": 1e3, "us": 1e6}[unit]

    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        name = label or func.__name__

        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            t0 = clock()
            try:
                return func(*args, **kwargs)
            finally:
                dt = (clock() - t0) * factor
                logger(f"[timed] {name} took {dt:.3f} {unit}")

        return wrapper

    return decorator


def rate_limit(
    max_calls: int,
    period: float,
    *,
    clock: Callable[[], float] = time.monotonic,
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Дозволяє не більше max_calls викликів за period секунд."""
    if max_calls < 1:
        raise ValueError("max_calls має бути не менше 1")
    if period <= 0:
        raise ValueError("period має бути додатним")

    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        calls: deque[float] = deque()

        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            now = clock()
            while calls and now - calls[0] >= period:
                calls.popleft()
            if len(calls) >= max_calls:
                raise RateLimitExceeded(
                    f"{func.__name__}: ліміт {max_calls} викликів за {period} с"
                )
            calls.append(now)
            return func(*args, **kwargs)

        return wrapper

    return decorator
