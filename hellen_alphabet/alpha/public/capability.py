"""Возможность: что объект разрешает с собой делать (устав, I4).

Потребитель обязан уважать объявление: UI не рисует правку для `readonly`,
а `readonly` и `editable` вместе — противоречие, а не «оба варианта».
"""

from __future__ import annotations

from collections.abc import Iterable
from enum import StrEnum


class Capability(StrEnum):
    """Словарь возможностей объекта."""

    READONLY = "readonly"
    EDITABLE = "editable"
    ARTIFACTS = "artifacts"
    SIMILARITY = "similarity"
    SYNC = "sync"


type Capabilities = frozenset[Capability]


def parse_capabilities(values: Iterable[str]) -> Capabilities:
    """Разобрать объявление возможностей и отвергнуть противоречие."""
    parsed: Capabilities = frozenset(Capability(value) for value in values)
    if Capability.READONLY in parsed and Capability.EDITABLE in parsed:
        raise ValueError("capabilities: readonly и editable взаимоисключающи")
    return parsed
