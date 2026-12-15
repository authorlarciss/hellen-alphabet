"""Вид объекта: открытая строка, объявленная в реестре продукта (устав, I3).

Новый вид — регистрация, а не релиз ядра. Поэтому `Kind` не enum: закрытый
перечень заставлял бы каждый продукт ждать новой версии алфавита.
"""

from __future__ import annotations

import re
from collections.abc import Iterable

KIND_RE = re.compile(r"[a-z][a-z0-9_]*(?:\.[a-z][a-z0-9_]*)*")


class Kind(str):
    """Открытый вид объекта: строчная латиница, цифры, `_` и `.`-сегменты."""

    __slots__ = ()

    def __new__(cls, value: str) -> Kind:
        if KIND_RE.fullmatch(value) is None:
            raise ValueError(f"вид {value!r}: нужны строчные dot-сегменты из латиницы, цифр и `_`")
        return super().__new__(cls, value)


class UnknownKindError(LookupError):
    """Вид не объявлен в реестре продукта."""

    def __init__(self, kind: Kind) -> None:
        self.kind = kind
        super().__init__(f"вид {str(kind)!r} не объявлен в реестре")


class KindRegistry:
    """Реестр видов продукта: только объявленные виды, без глобального состояния."""

    def __init__(self, kinds: Iterable[Kind | str] = ()) -> None:
        self._kinds: set[Kind] = set()
        for kind in kinds:
            self.register(kind)

    def register(self, kind: Kind | str) -> Kind:
        """Объявить вид; повторная регистрация того же вида — no-op."""
        parsed = self._parse(kind)
        self._kinds.add(parsed)
        return parsed

    def known(self, kind: Kind | str) -> bool:
        """Объявлен ли вид; невалидная строка — не вид, а не исключение."""
        try:
            return self._parse(kind) in self._kinds
        except ValueError:
            return False

    def require(self, kind: Kind | str) -> Kind:
        """Вернуть вид или отказать: неизвестный вид — ошибка, а не догадка."""
        parsed = self._parse(kind)
        if parsed not in self._kinds:
            raise UnknownKindError(parsed)
        return parsed

    def kinds(self) -> tuple[Kind, ...]:
        """Все объявленные виды в лексикографическом порядке."""
        return tuple(sorted(self._kinds))

    @staticmethod
    def _parse(kind: Kind | str) -> Kind:
        return kind if isinstance(kind, Kind) else Kind(kind)
