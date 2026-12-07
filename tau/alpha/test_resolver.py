"""tau/alpha: резолвер адресов — диспетчер по authority."""

from __future__ import annotations

import pytest

from hellen_alphabet.psi.contracts.alpha import (
    Address,
    IResolver,
    Resolver,
    UnknownAuthorityError,
)


class FakeResolver:
    """Резолвер для теста: запоминает адрес и возвращает маркер."""

    def __init__(self, authority: str, value: object) -> None:
        self.authority = authority
        self.value = value
        self.seen: list[Address] = []

    async def resolve(self, address: Address) -> object:
        self.seen.append(address)
        return self.value


class PropertyResolver:
    """Резолвер с authority как свойством: протокол не требует setter."""

    @property
    def authority(self) -> str:
        return "axis"

    async def resolve(self, address: Address) -> object:
        return address.id


def test_fake_resolver_satisfies_protocol() -> None:
    resolver: IResolver = FakeResolver("axis", "entity")
    assert resolver.authority == "axis"


def test_property_authority_satisfies_protocol() -> None:
    resolver: IResolver = PropertyResolver()
    assert resolver.authority == "axis"


async def test_resolve_dispatches_by_authority() -> None:
    resolver = Resolver()
    axis = FakeResolver("axis", "entity")
    ledger = FakeResolver("ledger", "session")
    resolver.register(axis)
    resolver.register(ledger)

    address = Address.parse("hellen://axis/entity/e1")
    assert await resolver.resolve(address) == "entity"
    assert axis.seen == [address]
    assert ledger.seen == []
    assert resolver.authorities == ("axis", "ledger")


async def test_unknown_authority_refused() -> None:
    resolver = Resolver()
    with pytest.raises(UnknownAuthorityError) as error:
        await resolver.resolve(Address.parse("hellen://agora/project/p1"))
    assert error.value.authority == "agora"


def test_duplicate_authority_refused() -> None:
    resolver = Resolver()
    resolver.register(FakeResolver("axis", "first"))
    with pytest.raises(ValueError, match="уже занят"):
        resolver.register(FakeResolver("axis", "second"))


def test_same_resolver_registration_is_idempotent() -> None:
    resolver = Resolver()
    axis = FakeResolver("axis", "entity")
    resolver.register(axis)
    resolver.register(axis)
    assert resolver.authorities == ("axis",)


def test_invalid_authority_refused() -> None:
    resolver = Resolver()
    with pytest.raises(ValueError, match="authority"):
        resolver.register(FakeResolver("Axis", "entity"))
