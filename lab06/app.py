"""Демонстрація замикань і декораторів."""

from lab06.closures import make_counter, make_logger
from lab06.decorators import RateLimitExceeded, rate_limit, timed


def run() -> None:
    """Запуск демонстраційного сценарію."""
    now = [0.0]
    log = make_logger("DEMO")
    counter = make_counter()

    @timed("api", unit="us", logger=make_logger("TIMER"), clock=lambda: now[0])
    @rate_limit(3, 10.0, clock=lambda: now[0])
    def api_call() -> int:
        return counter()

    for t in (0.0, 1.0, 2.0, 3.0, 9.9, 10.0, 11.0, 12.0):
        now[0] = t
        try:
            log(f"t={t:>4}: виклик №{api_call()}")
        except RateLimitExceeded as exc:
            log(f"t={t:>4}: відхилено ({exc})")
    log(f"Метадані збережено: {api_call.__name__}")
