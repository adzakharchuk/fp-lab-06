"""Тести замикань."""

from lab06.closures import make_counter, make_logger


def test_counter_keeps_state() -> None:
    c = make_counter(10)
    assert c() == 11
    assert c() == 12


def test_counters_are_independent() -> None:
    a, b = make_counter(), make_counter()
    a()
    a()
    assert b() == 1


def test_logger_uses_injected_sink() -> None:
    out: list[str] = []
    make_logger("INFO", out.append)("ready")
    assert out == ["[INFO] ready"]
