"""tau/alpha: адрес объекта — единственная схема ссылок."""

from __future__ import annotations

import dataclasses

import pytest

from hellen_alphabet.psi.contracts.alpha import Address

VALID = (
    "hellen://ledger/session/01J2Z",
    "hellen://ledger/turn/t-1",
    "hellen://ledger/summary/s_1",
    "hellen://axis/entity/e1",
    "hellen://axis/artifact/" + "a" * 64,
    "hellen://agora/project/p1",
    "hellen://axis-signatures/entity/e1",
    "hellen://axis/entity/a.b_c-d~E9",
)

INVALID = (
    "axis://entity/e1",
    "http://axis/entity/e1",
    "hellen://Axis/entity/e1",
    "hellen://axis/Entity/e1",
    "hellen://axis/entity/",
    "hellen://axis/entity/a/b",
    "hellen://axis/entity/e1?x=1",
    "hellen://axis/entity/e1#frag",
    "hellen://axis//e1",
    "hellen://axis/entity/e 1",
    " hellen://axis/entity/e1",
    "hellen://axis/entity/e1 ",
    "hellen://axis/entity/%20",
    "hellen:///entity/e1",
    "hellen://axis/entity",
)


@pytest.mark.parametrize("text", VALID)
def test_parse_roundtrip(text: str) -> None:
    address = Address.parse(text)
    assert str(address) == text
    authority, type_, id_ = text.removeprefix("hellen://").split("/")
    assert (address.authority, address.type, address.id) == (authority, type_, id_)


def test_direct_construction_is_canonical() -> None:
    address = Address(authority="axis", type="entity", id="e1")
    assert str(address) == "hellen://axis/entity/e1"


@pytest.mark.parametrize("text", INVALID)
def test_parse_rejects_non_canonical(text: str) -> None:
    with pytest.raises(ValueError):
        Address.parse(text)


@pytest.mark.parametrize(
    "parts",
    [
        {"authority": "Axis", "type": "entity", "id": "e1"},
        {"authority": "axis", "type": "Entity", "id": "e1"},
        {"authority": "axis", "type": "entity", "id": "e 1"},
        {"authority": "", "type": "entity", "id": "e1"},
        {"authority": "axis", "type": "", "id": "e1"},
        {"authority": "axis", "type": "entity", "id": ""},
    ],
)
def test_direct_construction_rejects_invalid_parts(parts: dict[str, str]) -> None:
    with pytest.raises(ValueError):
        Address(**parts)


def test_address_is_frozen_and_hashable() -> None:
    address = Address.parse("hellen://axis/entity/e1")
    with pytest.raises(dataclasses.FrozenInstanceError):
        address.id = "e2"  # type: ignore[misc]
    assert address == Address.parse("hellen://axis/entity/e1")
    assert len({address, Address.parse("hellen://axis/entity/e1")}) == 1
