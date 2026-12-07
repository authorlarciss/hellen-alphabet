"""Сборка приложения: единственное место, где модули соединяются."""

from __future__ import annotations

from hellen_alphabet.psi.application import Application
from hellen_alphabet.psi.context import Context
from hellen_alphabet.psi.contracts.sigma import LoggingConfig, setup_logging


def build_application(level: str = "INFO") -> Application:
    """Собрать приложение: контекст и журналирование."""
    context = Context()
    setup_logging(LoggingConfig(level=level))
    return Application(context)


__all__ = ["build_application"]
