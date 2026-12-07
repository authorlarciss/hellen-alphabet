"""Адрес объекта: единственная схема `hellen://<authority>/<type>/<id>`.

Ссылка между продуктами — строка адреса (устав, I1). Разбор и сборка живут
здесь, чтобы новый продукт не заводил собственный язык ссылок вроде
`axis://` или `agora://`.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

#: authority — домен продукта: `ledger`, `axis`, `agora`; строчная латиница.
AUTHORITY_RE = re.compile(r"[a-z][a-z0-9-]*")

#: type — вид объекта внутри authority: `session`, `entity`, `artifact`.
TYPE_RE = re.compile(r"[a-z][a-z0-9_-]*")

#: id — непрозрачный URL-safe токен; percent-кодирование не толкуется.
ID_RE = re.compile(r"[A-Za-z0-9._~-]+")

ADDRESS_RE = re.compile(r"hellen://([a-z][a-z0-9-]*)/([a-z][a-z0-9_-]*)/([A-Za-z0-9._~-]+)")


@dataclass(frozen=True, slots=True)
class Address:
    """Адрес объекта в пространстве `hellen`."""

    authority: str
    type: str
    id: str

    def __post_init__(self) -> None:
        if AUTHORITY_RE.fullmatch(self.authority) is None:
            raise ValueError(
                f"authority {self.authority!r}: нужна строчная латиница, цифры и дефис"
            )
        if TYPE_RE.fullmatch(self.type) is None:
            raise ValueError(f"type {self.type!r}: нужна строчная латиница, цифры, `_` и `-`")
        if ID_RE.fullmatch(self.id) is None:
            raise ValueError(f"id {self.id!r}: нужны символы `A-Z a-z 0-9 . _ ~ -`")

    @classmethod
    def parse(cls, text: str) -> Address:
        """Разобрать адрес; всё, что не канон, — ошибка, а не догадка."""
        match = ADDRESS_RE.fullmatch(text)
        if match is None:
            raise ValueError(f"адрес {text!r}: ожидается hellen://<authority>/<type>/<id>")
        return cls(authority=match[1], type=match[2], id=match[3])

    def __str__(self) -> str:
        return f"hellen://{self.authority}/{self.type}/{self.id}"
