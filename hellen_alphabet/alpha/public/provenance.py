"""Провенанс объекта: кто, из чего и когда (устав, I2).

Объекта без провенанса не существует: `actor`, `source` и tz-aware `at`
обязательны. Время нормализуется в UTC, чтобы записи одного события из
разных часовых поясов совпадали побайтно.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, datetime
from enum import StrEnum

from hellen_alphabet.alpha.public.address import Address


class Actor(StrEnum):
    """Кто породил объект."""

    USER = "user"
    AGENT = "agent"
    PLUGIN = "plugin"
    POLICY = "policy"


@dataclass(frozen=True, slots=True)
class Provenance:
    """Происхождение объекта: actor, source, at."""

    actor: Actor
    source: str
    at: datetime

    def __post_init__(self) -> None:
        if not isinstance(self.actor, Actor):
            raise TypeError("provenance.actor: ожидается Actor")
        if not self.source or any(char.isspace() for char in self.source):
            raise ValueError("provenance.source: нужен непустой токен без пробелов")
        if self.source.startswith("hellen://"):
            Address.parse(self.source)
        if self.at.tzinfo is None or self.at.utcoffset() is None:
            raise ValueError("provenance.at: нужен tz-aware datetime")
        object.__setattr__(self, "at", self.at.astimezone(UTC))

    @classmethod
    def now(cls, actor: Actor, source: str) -> Provenance:
        """Провенанс «сейчас» в UTC: не зависит от часового пояса машины."""
        return cls(actor=actor, source=source, at=datetime.now(UTC))
