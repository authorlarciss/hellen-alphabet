"""Резолвер адресов: один диспетчер `hellen://<authority>/...` (устав, I1).

Алфавит знает синтаксис адреса и правило «authority решает модуль», но не
знает ни одного продукта. Продукт реализует `IResolver` и регистрируется;
потребитель получает объект, не заводя второй язык ссылок.
"""

from __future__ import annotations

from typing import Protocol

from hellen_alphabet.alpha.public.address import AUTHORITY_RE, Address


class IResolver(Protocol):
    """Модуль, умеющий разрешить адреса своего authority."""

    @property
    def authority(self) -> str: ...

    async def resolve(self, address: Address) -> object: ...


class UnknownAuthorityError(LookupError):
    """Authority не зарегистрирован в резолвере."""

    def __init__(self, authority: str) -> None:
        self.authority = authority
        super().__init__(f"authority {authority!r} не зарегистрирован")


class Resolver:
    """Единственный вход в разрешение адресов: authority → `IResolver`."""

    def __init__(self) -> None:
        self._resolvers: dict[str, IResolver] = {}

    def register(self, resolver: IResolver) -> None:
        """Зарегистрировать резолвер; чужой authority не отбирается молча."""
        authority = resolver.authority
        if AUTHORITY_RE.fullmatch(authority) is None:
            raise ValueError(f"authority {authority!r}: нужна строчная латиница, цифры и дефис")
        existing = self._resolvers.get(authority)
        if existing is not None and existing is not resolver:
            raise ValueError(f"authority {authority!r} уже занят другим резолвером")
        self._resolvers[authority] = resolver

    async def resolve(self, address: Address) -> object:
        """Передать адрес резолверу его authority; неизвестный — отказ."""
        resolver = self._resolvers.get(address.authority)
        if resolver is None:
            raise UnknownAuthorityError(address.authority)
        return await resolver.resolve(address)

    @property
    def authorities(self) -> tuple[str, ...]:
        """Зарегистрированные authority в лексикографическом порядке."""
        return tuple(sorted(self._resolvers))
