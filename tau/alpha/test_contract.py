"""tau/alpha: контракт алфавита — поверхность и версия.

Тест фиксирует ровно те имена, которые продукты получают через
`psi.contracts.alpha`. Пятый тип или случайная утечка внутреннего имени —
провал, а не «мелочь».
"""

from __future__ import annotations

import pytest

import hellen_alphabet.alpha.public as public
import hellen_alphabet.psi.contracts.alpha as contract

EXPECTED = {
    "ALPHABET_VERSION",
    "Actor",
    "Address",
    "Capabilities",
    "Capability",
    "IResolver",
    "Kind",
    "KindRegistry",
    "Provenance",
    "Resolver",
    "UnknownAuthorityError",
    "UnknownKindError",
    "parse_capabilities",
}


def test_public_surface_is_exact() -> None:
    assert set(public.__all__) == EXPECTED


def test_contract_surface_matches_public() -> None:
    assert set(contract.__all__) == EXPECTED


def test_alphabet_version() -> None:
    assert contract.ALPHABET_VERSION == 1


@pytest.mark.parametrize("name", sorted(EXPECTED - {"ALPHABET_VERSION"}))
def test_contract_reexports_public_object(name: str) -> None:
    assert getattr(contract, name) is getattr(public, name)
