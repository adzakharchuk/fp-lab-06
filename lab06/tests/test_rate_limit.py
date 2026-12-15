"""Тести rate_limit з фейковим годинником."""

import pytest

from lab06.closures import make_counter
from lab06.decorators import RateLimitExceeded, rate_limit, timed


class FakeClock:
    def __init__(self) -> None:
        self.now = 0.0

    def __call__(self) -> float:
        return self.now


def test_allows_up_to_limit_then_rejects() -> None:
    clock = FakeClock()

    @rate_limit(2, 10.0, clock=clock)
    def f() -> str:
        return "ok"

    assert f() == "ok"
    assert f() == "ok"
    with pytest.raises(RateLimitExceeded):
        f()


def test_window_boundary() -> None:
    clock = FakeClock()

    @rate_limit(1, 10.0, clock=clock)
    def f() -> str:
        return "ok"

    f()
    clock.now = 9.99
    with pytest.raises(RateLimitExceeded):
        f()
    clock.now = 10.0
    assert f() == "ok"


def test_rejected_call_does_not_run_function() -> None:
    clock = FakeClock()
    counter = make_counter()

    @rate_limit(1, 5.0, clock=clock)
    def f() -> int:
        return counter()

    f()
    with pytest.raises(RateLimitExceeded):
        f()
    assert counter() == 2


def test_state_is_per_decorated_function() -> None:
    clock = FakeClock()
    limiter = rate_limit(1, 10.0, clock=clock)

    @limiter
    def a() -> int:
        return 1

    @limiter
    def b() -> int:
        return 2

    assert a() == 1
    assert b() == 2


def test_invalid_parameters() -> None:
    with pytest.raises(ValueError):
        rate_limit(0, 1.0)
    with pytest.raises(ValueError):
        rate_limit(1, 0.0)


def test_preserves_metadata() -> None:
    def f() -> int:
        """Док."""
        return 1

    g = rate_limit(1, 1.0)(f)
    assert g.__name__ == "f"
    assert g.__doc__ == "Док."
    assert g.__wrapped__ is f  # type: ignore[attr-defined]


def test_composition_timed_logs_rejected_call() -> None:
    clock = FakeClock()
    logs: list[str] = []

    @timed("f", logger=logs.append, clock=clock)
    @rate_limit(1, 10.0, clock=clock)
    def f() -> int:
        return 1

    f()
    with pytest.raises(RateLimitExceeded):
        f()
    assert len(logs) == 2
