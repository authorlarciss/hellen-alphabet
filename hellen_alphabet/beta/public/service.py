"""Логика модуля: чистые функции без ввода-вывода.

Пример роли beta в проекте алфавита: доменное правило поверх типа из
`psi.contracts.alpha`, без собственной копии адреса.
"""

from __future__ import annotations

from hellen_alphabet.psi.contracts.alpha import Address


def describe(address: Address) -> str:
    """Короткое описание адреса: authority и type через двоеточие."""
    return f"{address.authority}:{address.type}"
