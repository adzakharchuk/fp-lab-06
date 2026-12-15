"""Тести timed без реального часу."""

import pytest

from lab06.decorators import timed


def test_timed_uses_clock_and_logger() -> None:
    ticks = [0.0, 0.012345]
    logs: list[str] = []

    @timed("work", unit="ms", logger=logs.append, clock=lambda: ticks.pop(0))
    def work(x: int) -> int:
        return x * x

    assert work(5) == 25
    assert logs == ["[timed] work took 12.345 ms"]


def test_timed_logs_on_exception() -> None:
    ticks = [0.0, 2.0]
    logs: list[str] = []

    @timed(unit="s", logger=logs.append, clock=lambda: ticks.pop(0))
    def boom() -> None:
        raise RuntimeError("x")

    with pytest.raises(RuntimeError):
        boom()
    assert logs == ["[timed] boom took 2.000 s"]


def test_timed_preserves_metadata() -> None:
    def f() -> int:
        """Док."""
        return 1

    g = timed(logger=lambda _: None)(f)
    assert g.__name__ == "f"
    assert g.__doc__ == "Док."
    assert g.__wrapped__ is f  # type: ignore[attr-defined]
